---
type: "Dataset"
title: "Suelos de Bolivia - FAO/UNESCO"
description: "Información geoespacial de los suelos del mundo correspondiente a Bolivia, elaborado por la FAO-UNESCO y publicado entre 1974 y 1978 a escala 1:5 000000. En este trabajo, la FAO ha recogido información de perfiles de suelo de proyectos ejecutados anteriormente por este organismo. La información de…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/metadata.json"
    title: "Metadatos de geonode:suelos_4421f72f en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Suelos de Bolivia - FAO/UNESCO"
    alt_label:
      - "geonode:suelos_4421f72f"
      - "geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 264134
      sha256: "d71961060a1a6fb0f20dc9796111a07944136ee46f0052c72fa076b92dc0d394"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1248299
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241876
      sha256: "0bf5a0b15ddcef7d4610b48392f6ce9e4c7aa321d510860c9468560f0c34ebee"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034304, -22.903343, -57.453504, -9.666244]
---

# Suelos de Bolivia - FAO/UNESCO

Información geoespacial de los suelos del mundo correspondiente a Bolivia, elaborado por la FAO-UNESCO y publicado entre 1974 y 1978 a escala 1:5 000000. En este trabajo, la FAO ha recogido información de perfiles de suelo de proyectos ejecutados anteriormente por este organismo. La información de perfiles de suelos contenida en los volúmenes que acompañan este mapa de suelos del mundo (FAO-UNESCO, 1971-81), fue publicada en la taxonomía del suelo (encuesta sobre suelo Staff, 1972) que fue lanzada por el ISRIC. Para este trabajo, un total de 1700 perfiles de suelos fueron analizados y agrupados por la unidad de suelos y el grupo textural de la FAO. Lastimosamente, no todas las combinaciones de textura de la Unidad Tierra-Vegetal del suelo pudieron ser documentadas. Sin embargo, se solicito consejo a los expertos: Dr. F.Nachtergaele y el Dr. E. De Pauw (consultor de clasificación de suelo) para terminar los campos en los cuales no hubieron datos disponibles.

## Ficha técnica

- **Capa original:** `geonode:suelos_4421f72f`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-70.034304, -22.903343, -57.453504, -9.666244]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_suelos_4421f72f`).
[^metadata]: Metadatos de geonode:suelos_4421f72f en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_suelos_4421f72f/datapackage.json`).
