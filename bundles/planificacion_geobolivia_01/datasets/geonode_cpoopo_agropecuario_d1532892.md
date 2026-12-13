---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Agropecuarios, Bolivia (2018)"
description: "Información geoespacial relevante a los Programas Agropecuarios del Plan Director de la Cuenca del Lago Poopó, 193 proyectos relacionados a los rubros: Agrícola, Pecuario, Saneamiento y Viales. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/metadata.json"
    title: "Metadatos de geonode:cpoopo_agropecuario_d1532892 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Agropecuarios, Bolivia (2018)"
    alt_label:
      - "geonode:cpoopo_agropecuario_d1532892"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 27059
      sha256: "bf04e69e589f2793e1b0e687080cdd9de0a621441b72176cc1c9725bd2c6e5ed"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 129615
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44209
      sha256: "a321e70d94c58f553589aaf1ea4aed9ee9582e159b03861b781b3ce1f628a05a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.028023, -19.52964, -66.647186, -17.240028]
---

# Plan Director Cuenca Lago Poopó - Agropecuarios, Bolivia (2018)

Información geoespacial relevante a los Programas Agropecuarios del Plan Director de la Cuenca del Lago Poopó, 193 proyectos relacionados a los rubros: Agrícola, Pecuario, Saneamiento y Viales. Dato del Viceministerio de Recursos Hídricos y Riego a marzo 2018.

## Ficha técnica

- **Capa original:** `geonode:cpoopo_agropecuario_d1532892`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 193
- **Extensión WGS84:** `[-68.028023, -19.52964, -66.647186, -17.240028]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cpoopo_agropecuario_d1532892`).
[^metadata]: Metadatos de geonode:cpoopo_agropecuario_d1532892 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cpoopo_agropecuario_d1532892/datapackage.json`).
