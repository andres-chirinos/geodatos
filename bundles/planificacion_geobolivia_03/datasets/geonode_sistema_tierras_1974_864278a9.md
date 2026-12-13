---
type: "Dataset"
title: "Sistemas de tierras, Bolivia (1974)"
description: "Información geoespacial histórico que define 208 sistemas de tierra, descritos en base a sus características de ubicación, área fisiografía, altitud, geología, hidrología, clima, suelos, vegetación, potencial agrícola y de producción animal de cada sistema. Elaborado por la Misión Británica en Agri…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/metadata.json"
    title: "Metadatos de geonode:sistema_tierras_1974_864278a9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sistemas de tierras, Bolivia (1974)"
    alt_label:
      - "geonode:sistema_tierras_1974_864278a9"
      - "geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1553145
      sha256: "646a371be02e9aee45d0608517c8782726aef01d3116ac1955a91c1551d76bd5"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 5198527
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 385786
      sha256: "a663c2e340f18745965c1be0442d05fb8af54fac9ff1e6d7f0df6761f74db086"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040943, -22.967821, -57.427124, -9.664786]
---

# Sistemas de tierras, Bolivia (1974)

Información geoespacial histórico que define 208 sistemas de tierra, descritos en base a sus características de ubicación, área fisiografía, altitud, geología, hidrología, clima, suelos, vegetación, potencial agrícola y de producción animal de cada sistema. Elaborado por la Misión Británica en Agricultura Tropical del Directorate of Overseas Surveys, en colaboración con el Ministerio de Agricultura y el Instituto Nacional de Reforma Agraria y publicado junto al libro "El potencial agricola del uso de la tierra en Bolivia" en el año 1974 a escala 1:1750000.

## Ficha técnica

- **Capa original:** `geonode:sistema_tierras_1974_864278a9`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9)[^archive]
- **Fecha de archivado:** `2026-08-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 350
- **Extensión WGS84:** `[-70.040943, -22.967821, -57.427124, -9.664786]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_sistema_tierras_1974_864278a9`).
[^metadata]: Metadatos de geonode:sistema_tierras_1974_864278a9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_sistema_tierras_1974_864278a9/datapackage.json`).
