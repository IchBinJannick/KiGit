from dataclasses import dataclass

@dataclass
class BasicChange:      #Basic-Class for changes
    reference: str

#specific Changes that will be created and appended to DiffRes
@dataclass
class ComponentAdded(BasicChange):
    pass

@dataclass
class ComponentRemoved(BasicChange):
    pass

@dataclass
class ComponentMoved(BasicChange):
    old_pos: str
    new_pos: str

@dataclass
class ComponentValueChanged(BasicChange):
    reference: str
    old_value: str
    new_value: str


@dataclass
class DiffRes:
    changes: list[BasicChange]        #DiffRes is an Object that saves changes in a list, which can be later read
                                      # out in the CLI