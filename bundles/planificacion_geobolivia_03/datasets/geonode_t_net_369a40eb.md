---
type: "Dataset"
title: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012-2022"
description: "Este indicador establece el número de estudiantes, por cada 100 personas de 17 años, que egresan de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación superior en la siguiente gestión. F…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/metadata.json"
    title: "Metadatos de geonode:t_net_369a40eb en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012-2022"
    alt_label:
      - "geonode:t_net_369a40eb"
      - "geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1734452
      sha256: "3b6502f5de5ade9ecf619931525912f6a1e12ac2f315575458a1c57f4bd40e83"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5072166
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 215149
      sha256: "f5c2b3a7c664e2591b773ef2e24e98c1c38ea90afaf4bbf4b17b7336c978df64"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644825, -22.906568, -57.454433, -9.669631]
---

# Tasa de término neta de 6º de primaria del subsistema de educación regular según departamento y sexo, periodo 2012-2022

Este indicador establece el número de estudiantes, por cada 100 personas de 17 años, que egresan de sexto de primaria teniendo la edad teórica para cursar dicho año de escolaridad y que, por tanto, cuentan con los requisitos académicos para acceder a la educación superior en la siguiente gestión. FUENTE: Ministerio de Educación (Registros administrativos); Instituto Nacional de Estadística (Proyecciones de población).

## Ficha técnica

- **Capa original:** `geonode:t_net_369a40eb`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-69.644825, -22.906568, -57.454433, -9.669631]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_t_net_369a40eb`).
[^metadata]: Metadatos de geonode:t_net_369a40eb en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_t_net_369a40eb/datapackage.json`).
