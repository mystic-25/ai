#pip install pgmpy networkx matplotlib

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = DiscreteBayesianNetwork([('Rain','Sprinkler'),
                         ('Rain','WebGrass'),
                         ('Sprinkler','WebGrass')])

cpd_rain = TabularCPD(variable = 'Rain',
                      variable_card = 2,
                      values = [[0.7],[0.3]])

cpd_sprinkler = TabularCPD(
    variable = 'Sprinkler',
    variable_card = 2,
    values = [[0.4,0.9],
              [0.6,0.1]],
    evidence = ['Rain'],
    evidence_card = [2]
)  

cpd_wetgrass = TabularCPD(
    variable = 'WebGrass',
    variable_card = 2,
    values = [
        [1.0,0.1,0.1,0.01],
        [0.0,0.9,0.9,0.99]
    ],
    evidence = ['Rain','Sprinkler'],
    evidence_card = [2,2]
)

model.add_cpds(cpd_rain,cpd_sprinkler,cpd_wetgrass)

print("Model is valid: ",model.check_model())

inference = VariableElimination(model)

posterior = inference.query(variables=['Rain'],evidence={'WebGrass':1})

print("\nInference Results: P(Rain | WebGrass = True)\n")
print(posterior)