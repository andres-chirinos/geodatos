---
type: "Dataset"
title: "Plan Director Cuenca Río Tupiza - Fisiografía (2019)"
description: "Información geoespacial de la ubicación y la información relevante de la fisiografía de la cuenca, compuesta por; montañas, serranías, colinas y valles, conforman su paisaje. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/metadata.json"
    title: "Metadatos de geonode:criotupiza_fisiografia_abadac01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Tupiza - Fisiografía (2019)"
    alt_label:
      - "geonode:criotupiza_fisiografia_abadac01"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 980110
      sha256: "bfc9843365e60bffcb3df54f33bfd778deff517b831a88c275969aeb78d15c60"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3192105
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 185743
      sha256: "c1bb125bf8652e5f73e603ee718864e9dba1c335a8e29dc258b11a2ff9e0275d"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.320485, -21.51837, -65.656302, -21.061699]
---

# Plan Director Cuenca Río Tupiza - Fisiografía (2019)

Información geoespacial de la ubicación y la información relevante de la fisiografía de la cuenca, compuesta por; montañas, serranías, colinas y valles, conforman su paisaje. Información obtenida del Viceministerio de Recursos Hídricos y Riego, ha febrero del 2019.

## Ficha técnica

- **Capa original:** `geonode:criotupiza_fisiografia_abadac01`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 63
- **Extensión WGS84:** `[-66.320485, -21.51837, -65.656302, -21.061699]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criotupiza_fisiografia_abadac01`).
[^metadata]: Metadatos de geonode:criotupiza_fisiografia_abadac01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criotupiza_fisiografia_abadac01/datapackage.json`).
