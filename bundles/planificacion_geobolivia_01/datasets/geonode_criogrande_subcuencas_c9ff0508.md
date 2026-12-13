---
type: "Dataset"
title: "Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia"
description: "Información geoespacial de las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/metadata.json"
    title: "Metadatos de geonode:criogrande_subcuencas_c9ff0508 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia"
    alt_label:
      - "geonode:criogrande_subcuencas_c9ff0508"
      - "geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2450955
      sha256: "c1026b1a0a48417d09d61b80e2d99f7c70b61f313cb019baf4aae0da8f8b682e"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6951192
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 305560
      sha256: "d82716e0a425b701ee1649592aaeacc01660c182d8918e90b00e534b4d57fbc2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.892401, -20.100009, -62.472788, -15.924169]
---

# Plan Director de la Cuenca Río Grande - Subcuencas, Bolivia

Información geoespacial de las Subcuencas del Plan Director del Río Grande, delimitación de cuencas realizadas según la metodología Pfafstetter. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:criogrande_subcuencas_c9ff0508`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.892401, -20.100009, -62.472788, -15.924169]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_criogrande_subcuencas_c9ff0508`).
[^metadata]: Metadatos de geonode:criogrande_subcuencas_c9ff0508 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_criogrande_subcuencas_c9ff0508/datapackage.json`).
