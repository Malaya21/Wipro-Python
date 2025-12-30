'''While we are designing large functional units we use an abstract class.
When we want to provide a common interface for different implementations of a component,
we use an abstract class.
 
Why use Abstract Base Classes :
By defining an abstract base class,
you can define a common Application Program Interface(API) for a set of subclasses.
This capability is especially useful in situations where a third-party is going to provide implementations,
such as with plugins, but can also help you when working in a large
team or with a large code-base where keeping all classes in your mind
is difficult or not possible.'''
 
from abc import ABC, abstractmethod

class Help4code(ABC):  # abstract class
    @abstractmethod  # decorator
    def training(self):  # abstract method
        pass

    @abstractmethod
    def placement(self):
        pass

class Ashish(Help4code):
    def training(self):
        print('C . C++ . Java')
    
    def placement(self):
        print('Placement in c and java')
class Ankush(Help4code):
    def training(self):
        print('Python || Django')
    
    def placement(self):
        print('Python placement')


obj = Ankush()
obj.training()
obj.placement()
obj = Ashish()
obj.training()
obj.placement()
