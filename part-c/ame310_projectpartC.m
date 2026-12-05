%% closed system piston-cylinder filled with air and 2 springs
% assumptions: ideal gas, constant specific heats, all gas molecules have
% same shape and mass, all collisions between molecules are elastic, no
% leakage, quasi-static piston motion, moving boundary, energy transfer
% permitted, continuum assumption, mass-less piston, springs have the same 
% spring constant
% problem 4.129 from textbook

%% constants
air_mass = 5; % mass of air, kg
P_0 = 100; % atmospheric pressure, kPa
V_0 = 0; % m^3

%% adjustable parameters
fprintf('State 1 parameters \n')
initialV = "Enter V_1 (m^3): ";
V_1 = input(initialV); % initial volume, m^3

initialT = "Enter T_1 (K): ";
T_1 = input(initialT); % initial temperature, K

%% calculated properties
P_1 = (air_mass*0.287*T_1)/V_1;

% state 2 calculations
c = (P_1-P_0)/(V_1-V_0); % spring constant, kPa/m^3

choose_pvt = "Select one to change for state 2 (P, V, T): ";
var3 = input(choose_pvt, "s");
if strcmpi(var3, "P")
    enter_P = "Enter P_2: ";
    P_2 = input(enter_P); % kPa
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "V")
        enter_V = "Enter V_2: ";
        V_2 = input(enter_V); % m^3
        T_2 = (P_2*V_2)/(air_mass*0.287); % ideal gas equation, K
    elseif strcmpi(var4, "T")
        enter_T = "Enter T_2: ";
        T_2 = input(enter_T); % K
        V_2 = (P_1/P_2)*V_1; % ideal gas equation, m^3
    else
        V_2 = (P_1/P_2)*V_1;
        T_2 = (P_2*V_2)/(air_mass*0.287);
    end
elseif strcmpi(var3, "V")
    enter_V = "Enter V_2: ";
    V_2 = input(enter_V);
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "P")
        enter_P = "Enter P_2: ";
        P_2 = input(enter_P); 
        T_2 = (P_2*V_2)/(air_mass*0.287); 
    elseif strcmpi(var4, "T")
        enter_T = "Enter T_2: ";
        T_2 = input(enter_T);
        P_2 = (V_1/V_2)*P_1;
    else
        P_2 = P_0 + c*V_2;
        T_2 = (P_2*V_2)/(air_mass*0.287);
    end
else 
    enter_T = "Enter T_2: ";
    T_2 = input(enter_T);
    another_pvt = "Select another to change or type 'N': ";
    var4 = input(another_pvt,"s");
    if strcmpi(var4, "P")
        enter_P = "Enter P_2: ";
        P_2 = input(enter_P); 
        V_2 = T_2*(V_1/T_1);
    elseif strcmpi(var4, "V")
        enter_V = "Enter V_2: ";
        V_2 = input(enter_V);
        P_2 = T_2*(P_1/T_1);
    else
        P_2 = T_2*(P_1/T_1);
        V_2 = T_2*(V_1/T_1);
    end
end

cp = 1.004; % specific heat, kJ/kg*K
cv = 0.717; % specific heat, kJ/kg*K

if V_2-V_1 == 0
    W1 = 0; % work, kJ
elseif P_2-P_1 == 0
    W1 = P_1*(V_2-V_1);
elseif c ~= 0 % sees if there's a spring constant if c is nonzero 
    W1 = 0.5*(P_2+P_1)*(V_2-V_1);
elseif P_1*V_1 == P_2*V_2 % when n = 1
    W1 = P_1*V_1*log(V_2/V_1);
else
    n = (log(P_1/P_2))/log(V_2/V_1);
    W1 = (P_2*V_2-P_1*V_1)/(1-n);
end

% state 3
choose_pvt = "Select one to change for state 3 (P, V, T): ";
var5 = input(choose_pvt, "s");
if strcmpi(var5, "P")
    enter_P = "Enter P_3: ";
    P_3 = input(enter_P); % kPa
    another_pvt = "Select another to change or type 'N': ";
    var6 = input(another_pvt,"s");
    if strcmpi(var6, "V")
        enter_V = "Enter V_3: ";
        V_3 = input(enter_V); % m^3
        T_3 = (P_3*V_3)/(air_mass*0.287); % K
    elseif strcmpi(var6, "T")
        enter_T = "Enter T_3: ";
        T_3 = input(enter_T); 
        V_3 = (P_2/P_3)*V_2;
    else
        V_3 = (P_3-P_2)/(2*c) + V_2; % rearrange spring equation for V2
        T_3 = (P_3*V_3)/(air_mass*0.287);
    end
elseif strcmpi(var5, "V")
    enter_V = "Enter V_3: ";
    V_3 = input(enter_V);
    another_pvt = "Select another to change or type 'N': ";
    var6 = input(another_pvt,"s");
    if strcmpi(var6, "P")
        enter_P = "Enter P_3: ";
        P_3 = input(enter_P); 
        T_3 = (P_3*V_3)/(air_mass*0.287); 
    elseif strcmpi(var6, "T")
        enter_T = "Enter T_3: ";
        T_3 = input(enter_T);
        P_3 = (V_2/V_3)*P_2;
    else
        P_3 = P_2 + 2*c*V_3;
        T_3 = (P_3*V_3)/(air_mass*0.287);
    end
else 
    enter_T = "Enter T_3: ";
    T_3 = input(enter_T);
    another_pvt = "Select another to change or type 'N': ";
    var6 = input(another_pvt,"s");
    if strcmpi(var6, "P")
        enter_P = "Enter P_3: ";
        P_3 = input(enter_P); 
        V_3 = T_3*(V_2/T_2);
    elseif strcmpi(var6, "V")
        enter_V = "Enter V_3: ";
        V_3 = input(enter_V);
        P_3 = T_3*(P_2/T_2);
    else
        P_3 = T_3*(P_2/T_2);
        V_3 = T_3*(V_2/T_2);
    end
end

if V_2-V_1 == 0
    W2 = 0; % work, kJ
elseif P_2-P_1 == 0
    W2 = P_3*(V_3-V_2);
elseif c ~= 0
    W2 = 0.5*(P_3+P_2)*(V_3-V_2);
elseif P_2*V_2 == P_3*V_3 % when n = 1
    W2 = P_2*V_2*log(V_3/V_3);
else
    n = (log(P_2/P_3))/log(V_3/V_2);
    W2 = (P_3*V_3-P_2*V_2)/(1-n);
end

totalW = W1 + W2;

%% printing properties
fprintf(['The pressure when the piston touches the second spring ' ...
    'is %.2f kPa\n'], P_2)
fprintf('P_3 = %.2f kPa\nV_3 = %.2f m^3\nT_3 = %.2f K\n', P_3, V_3, T_3)
fprintf('The total work done by the air is %.2f kJ\n', totalW)

figure(1)
plot(V_1, P_1, 'r*', 'LineWidth', 2)
hold on
grid on; grid minor;
plot(V_2, P_2, 'b*', 'LineWidth', 2)
plot(V_3, P_3, 'g*', 'LineWidth', 2)
xlabel('Volume, m^3')
ylabel('Pressure, kPa')
title('P-V Diagram')

x = linspace(V_1, V_2, 100);
y = ((P_2 - P_1)/(V_2 - V_1))*x + 100;
line(x, y, 'Color', 'k', 'LineWidth', 1)
x = linspace(V_2, V_3, 100);
y = ((P_3-P_2)/(V_3-V_2))*x - 477.86;
line(x, y, 'Color', 'k', 'LineWidth', 1)

legend(["State 1", "State 2", "State 3", "Process Path"])
