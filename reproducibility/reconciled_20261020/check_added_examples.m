% Exact worked-example checks; MATLAB execution has not been performed here.
% These checks are not experimental results or a proof of novelty.
clear; clc;
I = eye(2); X = [0 1; 1 0]; Z = diag([1 -1]);
plus = [1;1]/sqrt(2); minus = [1;-1]/sqrt(2);
bell = [1;0;0;1]/sqrt(2); B = bell*bell'; IZ = kron(I,Z);
tol = 1e-11;
for eta = linspace(0,1,101)
    w = (1+eta)/2*B + (1-eta)/2*IZ*B*IZ;
    % Explicit index loops avoid MATLAB/Python reshape-order ambiguity.
    pt = zeros(4); ma = zeros(2); mb = zeros(2);
    for a=1:2
        for b=1:2
            for c=1:2
                for d=1:2
                    pt(2*(a-1)+d,2*(c-1)+b) = w(2*(a-1)+b,2*(c-1)+d);
                end
            end
            for k=1:2
                ma(a,b) = ma(a,b) + w(2*(a-1)+k,2*(b-1)+k);
                mb(a,b) = mb(a,b) + w(2*(k-1)+a,2*(k-1)+b);
            end
        end
    end
    assert(norm(ma-I/2,'fro')<tol && norm(mb-I/2,'fro')<tol);
    assert(max(abs(sort(eig(pt))-sort([.5;.5;eta/2;-eta/2])))<tol);
    assert(abs(trace(w*kron(X,X))-eta)<tol);
    assert(abs(trace(w*kron(Z,Z))-1)<tol);
    assert(abs(bell'*w*bell-(1+eta)/2)<tol);
end
for theta = [linspace(-pi,pi,65),0,pi/20,1e-5]
    U = diag(exp(-.5i*theta*[1,-1])); p = sin(theta/2)^2;
    a = plus*plus'; b = a;
    for n=0:100
        assert(abs(minus'*a*minus-sin(n*theta/2)^2)<tol);
        assert(abs(minus'*b*minus-(1-cos(theta)^n)/2)<tol);
        a = U*a*U'; b = (1-p)*b+p*Z*b*Z;
    end
end
disp('Finite matrix checks PASS; no hardware or novelty conclusion follows.');

% Generate MATLAB versions only when this script is actually run in MATLAB.
% Filenames distinguish them from the supplied Python preview figures.
eta = linspace(0,1,101);
f1=figure('Color','w','Units','inches','Position',[1 1 6.7 2.9]);
tiledlayout(1,2,'TileSpacing','compact','Padding','compact');
nexttile; plot(eta,eta,'-','Color',[0 .447 .698],'LineWidth',1.6); hold on;
plot(eta,ones(size(eta)),'--','Color',[.835 .369 0],'LineWidth',1.6);
xlim([0 1]); ylim([-.05 1.12]); xlabel('Coherence multiplier eta');
ylabel('Joint expectation'); title('a  Basis-dependent correlation');
legend('XX = eta','ZZ = 1','Location','southeast','Box','off');
nexttile; plot(eta,-eta/2,'-','Color',[0 .447 .698],'LineWidth',1.6); hold on;
yline(0,'k--'); xlim([0 1]); ylim([-.55 .06]); xlabel('Coherence multiplier eta');
ylabel('Minimum partial-transpose eigenvalue'); title('b  Entanglement witness');
exportgraphics(f1,'fig_joint_state_matlab.pdf','ContentType','vector');
n=0:40; theta=pi/20;
qc=sin(n*theta/2).^2; qs=(1-cos(theta).^n)/2;
f2=figure('Color','w','Units','inches','Position',[1 1 6.7 2.8]);
plot(n,qc,'o-','Color',[0 .447 .698],'LineWidth',1.6,'MarkerSize',3); hold on;
plot(n,qs,'s--','Color',[.835 .369 0],'LineWidth',1.6,'MarkerSize',3);
xlim([0 40]); ylim([-.04 1.08]); xlabel('Number of identical uses n');
ylabel('X-minus outcome probability'); title('Matched one-use probability, different composition');
legend('Fixed coherent rotation','Independent phase flips','Location','northeast','Box','off');
exportgraphics(f2,'fig_composition_matlab.pdf','ContentType','vector');
% Optional comparison with the exact Python curves supplied in this package.
if isfile('composition_curves.csv')
    ref=readmatrix('composition_curves.csv');
    assert(max(abs(ref(:,3)-qc'))<tol && max(abs(ref(:,4)-qs'))<tol);
end
