---
type: "Dataset"
title: "Plan Director Cuenca Río Rocha - Comunidades, Bolivia"
description: "Información geoespacial de las 697 comunidades que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, datos del Instituto Nacional de Estadística (INE), información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/metadata.json"
    title: "Metadatos de geonode:crocha_comunidades_984d1ec8 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Rocha - Comunidades, Bolivia"
    alt_label:
      - "geonode:crocha_comunidades_984d1ec8"
      - "geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 44249
      sha256: "d7590ee7ddfa1c432356c7a244cea936de3e9eb10e6f243def1af88480b4b161"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 256818
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65277
      sha256: "4f447ed3ab609bce9b15b6b0d28b6947e46d2e86f3e7bee43034fbb5bcd0ca55"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.486339, -17.861882, -65.613256, -17.267061]
---

# Plan Director Cuenca Río Rocha - Comunidades, Bolivia

Información geoespacial de las 697 comunidades que se hallan en la Cuenca del Río Rocha del Departamento de Cochabamba, datos del Instituto Nacional de Estadística (INE), información del Viceministerio de Recursos Hídricos y Riego, ha mayo del 2017.

## Ficha técnica

- **Capa original:** `geonode:crocha_comunidades_984d1ec8`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 697
- **Extensión WGS84:** `[-66.486339, -17.861882, -65.613256, -17.267061]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_crocha_comunidades_984d1ec8`).
[^metadata]: Metadatos de geonode:crocha_comunidades_984d1ec8 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_crocha_comunidades_984d1ec8/datapackage.json`).
