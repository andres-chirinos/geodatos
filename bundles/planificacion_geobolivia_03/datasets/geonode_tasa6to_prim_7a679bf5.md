---
type: "Dataset"
title: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012 - 2022"
description: "Este indicador establece el número de estudiantes, por cada 100 personas de 11 años, que se promueven de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación secundaria en la siguiente ges…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/metadata.json"
    title: "Metadatos de geonode:tasa6to_prim_7a679bf5 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012 - 2022"
    alt_label:
      - "geonode:tasa6to_prim_7a679bf5"
      - "geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1734913
      sha256: "c6211339fa26ebe49be4bed8208421ffe45861f78a0096cbabdd83540bdfadfb"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5072543
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215470
      sha256: "205400b4cfcea5adf733d2817b6360fa3c81e77e35b833ec42736542426b84d0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012 - 2022

Este indicador establece el número de estudiantes, por cada 100 personas de 11 años, que se promueven de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación secundaria en la siguiente gestión con la edad teórica correspondiente (12 años de edad). Cuando la tasa alcanza un valor del 100% indica que toda la población con edad teórica de cursar sexto de primaria ha concluido satisfactoriamente dicho año de escolaridad. Esto significaría que todos los estudiantes de 11 años han cumplido sin alteraciones los itinerarios escolares esperados. Por otra parte, muestra que el sistema educativo ha tenido la capacidad suficiente para atender a la población de esa cohorte de edad.

## Ficha técnica

- **Capa original:** `geonode:tasa6to_prim_7a679bf5`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_tasa6to_prim_7a679bf5`).
[^metadata]: Metadatos de geonode:tasa6to_prim_7a679bf5 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_tasa6to_prim_7a679bf5/datapackage.json`).
