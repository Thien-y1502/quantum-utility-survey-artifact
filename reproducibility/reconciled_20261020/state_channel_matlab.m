function state_channel_matlab(outdir)
% STATE_CHANNEL_MATLAB Exact qubit example, not a hardware experiment.
% Usage: state_channel_matlab(pwd)
% MATLAB R2020a or newer (exportgraphics); no specialist toolbox required.
% Authoring status: independently checked in Python; not executed in MATLAB.
% Choi convention: input first, C = J/2. Ground state is |0>, r_z=+1.
if nargin == 0, outdir = fileparts(mfilename('fullpath')); end
if ~exist(outdir,'dir'), mkdir(outdir); end
tol=1e-12; gammas=linspace(0,1,101)'; gstar=.55;
I=eye(2); X=[0 1;1 0]; Y=[0 -1i;1i 0]; Z=diag([1 -1]);
P0=diag([1 0]); P1=diag([0 1]); Pp=(I+X)/2; Pm=(I-X)/2;
rho=@(r) (I+r(1)*X+r(2)*Y+r(3)*Z)/2;
curves=zeros(numel(gammas),5); maxerr=0;
for n=1:numel(gammas)
    g=gammas(n); [K0,K1]=kraus(g);
    maxerr=checknear(maxerr,K0'*K0+K1'*K1,I,tol);
    J=choi(@(A) channel(A,g));
    maxerr=checknear(maxerr,J,J',tol);
    % Partial trace over output: trace each 2-by-2 input-index block.
    ptr=zeros(2);
    for i=1:2
        for j=1:2
            ptr(i,j)=trace(J((2*i-1):(2*i),(2*j-1):(2*j)));
        end
    end
    maxerr=checknear(maxerr,ptr,I,tol);
    maxerr=checknear(maxerr,sort(real(eig(J/2))),[0;0;g/2;1-g/2],tol);
    % MATLAB column stacking already implements input-first vectorization.
    maxerr=checknear(maxerr,J,K0(:)*K0(:)'+K1(:)*K1(:)',tol);
    states=[zeros(1,3);eye(3);-eye(3);.2 .3 -.4];
    for k=1:size(states,1)
        r=states(k,:); A=rho(r); B=channel(A,g);
        rp=[sqrt(1-g)*r(1),sqrt(1-g)*r(2),(1-g)*r(3)+g];
        maxerr=checknear(maxerr,B,rho(rp),tol);
        maxerr=checknear(maxerr,trace(B),1,tol);
        assert(min(real(eig(B)))>=-tol,'Output positivity failed');
    end
    B=channel(Pp,g);
    px=real(trace(Pp*B)); pz=real(trace(P1*B));
    dx=sum(svd(channel(Pp,g)-channel(Pm,g)))/2;
    dz=sum(svd(channel(P0,g)-channel(P1,g)))/2;
    maxerr=checknear(maxerr,[px pz dx dz], ...
        [(1+sqrt(1-g))/2 (1-g)/2 sqrt(1-g) 1-g],tol);
    curves(n,:)=[g px pz dx dz];
end
Ctrans=choi(@(A) A.')/2; % transpose, NOT conjugate transpose
maxerr=checknear(maxerr,sort(real(eig(Ctrans))),[-.5;.5;.5;.5],tol);
maxerr=checknear(maxerr,channel(rho([.2 .3 -.4]),0),rho([.2 .3 -.4]),tol);
maxerr=checknear(maxerr,channel(rho([.2 .3 -.4]),1),P0,tol);
theta=linspace(0,2*pi,361)'; x=cos(theta); z=sin(theta);
xo=sqrt(1-gstar)*x; zo=(1-gstar)*z+gstar;
ev=sort(real(eig(choi(@(A) channel(A,gstar))/2)));
evt=sort(real(eig(Ctrans)));
writetable(array2table(curves,'VariableNames', ...
    {'gamma','p_X_plus','p_Z_one','D_x','D_z'}),fullfile(outdir,'matlab_curves.csv'));
writetable(array2table([theta x z xo zo],'VariableNames', ...
    {'theta','input_rx','input_rz','output_rx','output_rz'}),fullfile(outdir,'matlab_geometry.csv'));
writetable(array2table([(1:4)' ev evt],'VariableNames', ...
    {'ordered_index','amplitude_damping','transpose'}),fullfile(outdir,'matlab_spectrum.csv'));
blue=[0 .447 .698]; orange=[.835 .369 0];
f=figure('Color','w','Units','centimeters','Position',[2 2 18 14.5]);
tiledlayout(2,2,'TileSpacing','compact','Padding','compact');
nexttile;
h1=plot(x,z,'-','Color',blue,'LineWidth',1.2); hold on;
h2=plot(xo,zo,'--','Color',orange,'LineWidth',1.2);
t=(0:7)'*pi/4; ax=cos(t); az=sin(t);
quiver(ax,az,sqrt(1-gstar)*ax-ax,(1-gstar)*az+gstar-az,0, ...
    'Color',[.5 .5 .5],'LineWidth',.6,'HandleVisibility','off');
axis equal; xlim([-1.12 1.12]); ylim([-1.12 1.12]);
xlabel('r_x'); ylabel('r_z'); title('(a) Bloch section: r_y=0, \gamma=0.55');
legend([h1 h2],{'Input boundary','Damped boundary'},'Location','southwest','Box','off');
nexttile;
yline(0,'-','Color',[.5 .5 .5],'HandleVisibility','off'); hold on;
plot((1:4)-.045,ev,'o','Color',blue,'LineWidth',1.2);
plot((1:4)+.045,evt,'s','Color',orange,'LineWidth',1.2);
xticks(1:4); ylim([-.65 .9]); xlabel('Ordered eigenvalue index');
ylabel('Eigenvalue of C=J/2'); title('(b) Reference-system validity');
legend({'Amplitude damping','Transpose (non-CP)'},'Location','northwest','Box','off');
nexttile;
plot(gammas,curves(:,2),'o-','Color',blue,'MarkerIndices',1:20:101,'MarkerSize',3); hold on;
plot(gammas,curves(:,3),'s--','Color',orange,'MarkerIndices',1:20:101,'MarkerSize',3);
xlim([0 1]); ylim([-.03 1.05]); xlabel('Decay probability \gamma'); ylabel('Probability');
title('(c) Measurement choice: fixed |+> input'); legend({'p_{X+}','p_{Z1}'},'Box','off');
nexttile;
plot(gammas,curves(:,4),'o-','Color',blue,'MarkerIndices',1:20:101,'MarkerSize',3); hold on;
plot(gammas,curves(:,5),'s--','Color',orange,'MarkerIndices',1:20:101,'MarkerSize',3);
xlim([0 1]); ylim([-.03 1.05]); xlabel('Decay probability \gamma'); ylabel('Trace distance');
title('(d) Input-pair dependence'); legend({'D_x: |+>, |->','D_z: |0>, |1>'},'Box','off');
set(findall(f,'Type','axes'),'FontName','Arial','FontSize',8,'Box','off');
exportgraphics(f,fullfile(outdir,'fig_state_channel_matlab.pdf'),'ContentType','vector');
exportgraphics(f,fullfile(outdir,'fig_state_channel_matlab.png'),'Resolution',300);
savefig(f,fullfile(outdir,'fig_state_channel_matlab.fig'));
fid=fopen(fullfile(outdir,'matlab_checks.txt'),'w');
assert(fid~=-1,'Cannot write check log');
cleanup=onCleanup(@() fclose(fid)); %#ok<NASGU>
fprintf(fid,'PASS: finite-dimensional worked-example checks only\n');
fprintf(fid,'MATLAB %s\nmaximum residual %.17g\ntolerance %.17g\n',version,maxerr,tol);
fprintf('PASS; maximum residual %.3g. Files: %s\n',maxerr,outdir);
end

function [K0,K1]=kraus(g)
assert(isscalar(g) && isreal(g) && isfinite(g) && g>=0 && g<=1, ...
    'gamma must be a real scalar in [0,1]');
K0=diag([1 sqrt(1-g)]); K1=[0 sqrt(g);0 0];
end

function B=channel(A,g)
[K0,K1]=kraus(g); B=K0*A*K0'+K1*A*K1';
end

function J=choi(fn)
J=zeros(4);
for i=1:2
    for j=1:2
        E=zeros(2); E(i,j)=1; J=J+kron(E,fn(E));
    end
end
end

function maxerr=checknear(maxerr,A,B,tol)
R=A-B; err=max(abs(R(:))); maxerr=max(maxerr,err);
assert(isfinite(err) && err<=tol,'Matrix identity test failed');
end
