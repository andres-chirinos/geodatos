---
type: "Dataset"
title: "Layer 16 uc bufeo"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/metadata.json"
    title: "Metadatos de geonode:layer_16_uc_bufeo_14ac4369 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Layer 16 uc bufeo"
    alt_label:
      - "geonode:layer_16_uc_bufeo_14ac4369"
      - "geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11223555
      sha256: "2a9befb9e9d4285d6dfc40921e0616d963462f11cec766018fbe03afb5e100e5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 24037650
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 672279
      sha256: "760b44b150ef55ef49e49b9cc2c8c2eaa8936c748b3da0744965cae7f3590611"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.658659, -17.345902, -60.370871, -9.660313]
---

# Layer 16 uc bufeo

Capa geográfica publicada en el catálogo local de GeoBolivia.

## Ficha técnica

- **Capa original:** `geonode:layer_16_uc_bufeo_14ac4369`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:3395`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-68.658659, -17.345902, -60.370871, -9.660313]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_layer_16_uc_bufeo_14ac4369`).
[^metadata]: Metadatos de geonode:layer_16_uc_bufeo_14ac4369 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_layer_16_uc_bufeo_14ac4369/datapackage.json`).
