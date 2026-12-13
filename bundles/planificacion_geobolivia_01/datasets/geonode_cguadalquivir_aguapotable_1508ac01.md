---
type: "Dataset"
title: "Plan Director de la Cuenca Río Guadalquivir - Agua Potable, Bolivia"
description: "Muestra la distribución de Agua Potable (Otros Programas) corte mes de Julio la gestión 2017. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/metadata.json"
    title: "Metadatos de geonode:cguadalquivir_aguapotable_1508ac01 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director de la Cuenca Río Guadalquivir - Agua Potable, Bolivia"
    alt_label:
      - "geonode:cguadalquivir_aguapotable_1508ac01"
      - "geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 9720
      sha256: "67b153f1a876edcd2adab11437f105a9cfcdeddbbbace0455a9fd6cd0fe4bc29"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23838
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24854
      sha256: "100cf213465c2006fa5333b189a7ce5a6a6ff224d9e0fcf49d532282533003a2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.99526, -22.046237, -64.448614, -21.349978]
---

# Plan Director de la Cuenca Río Guadalquivir - Agua Potable, Bolivia

Muestra la distribución de Agua Potable (Otros Programas) corte mes de Julio la gestión 2017. Dato del Viceministerio de Recursos Hídricos y Riego a mayo 2017.

## Ficha técnica

- **Capa original:** `geonode:cguadalquivir_aguapotable_1508ac01`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 38
- **Extensión WGS84:** `[-64.99526, -22.046237, -64.448614, -21.349978]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_cguadalquivir_aguapotable_1508ac01`).
[^metadata]: Metadatos de geonode:cguadalquivir_aguapotable_1508ac01 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_cguadalquivir_aguapotable_1508ac01/datapackage.json`).
