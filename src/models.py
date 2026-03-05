from neomodel.sync_.node import StructuredNode
from neomodel.sync_.relationship import StructuredRel
from neomodel.sync_.relationship_manager import RelationshipTo, RelationshipFrom
from neomodel.properties import StringProperty, IntegerProperty

class RatingRel(StructuredRel):
    score = IntegerProperty(required=True)

class Genre(StructuredNode):
    name = StringProperty(unique_index=True, required=True)

class Actor(StructuredNode):
    name = StringProperty(unique_index=True, required=True)

class Director(StructuredNode):
    name = StringProperty(unique_index=True, required=True)

class User(StructuredNode):
    name = StringProperty(unique_index=True, required=True)
    rated_movies = RelationshipTo('Movie', 'RATED', model=RatingRel)

class Movie(StructuredNode):
    title = StringProperty(unique_index=True, required=True)
    genre = RelationshipTo('Genre', 'IN_GENRE')
    actors = RelationshipFrom('Actor', 'ACTED_IN')
    directors = RelationshipFrom('Director', 'DIRECTED')
    rated_by = RelationshipFrom('User', 'RATED', model=RatingRel)