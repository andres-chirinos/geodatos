---
type: "Dataset"
title: "Pob bovinos"
description: "Capa geográfica publicada en el catálogo local de GeoBolivia."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/metadata.json"
    title: "Metadatos de geonode:pob_bovinos_7057fbb6 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Pob bovinos"
    alt_label:
      - "geonode:pob_bovinos_7057fbb6"
      - "geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7040010
      sha256: "cd6d19a6f0d49ab4a6fa1ec733fa58d7ac5e63e8290f0ad0930426e490e8c29a"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 22698935
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1875804
      sha256: "7ff72e7b983e82eb67a1151a8a5577f32a5fb1b39952762dd8302c844ca542df"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644895, -22.906565, -57.454849, -9.669644]
---

# Pob bovinos

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:pob_bovinos_7057fbb6`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 307
- **Extensión WGS84:** `[-69.644895, -22.906565, -57.454849, -9.669644]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_pob_bovinos_7057fbb6`).
[^metadata]: Metadatos de geonode:pob_bovinos_7057fbb6 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_pob_bovinos_7057fbb6/datapackage.json`).
