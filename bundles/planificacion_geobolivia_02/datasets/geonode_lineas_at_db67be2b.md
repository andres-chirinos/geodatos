---
type: "Dataset"
title: "Red eléctrica de alta tensión en Bolivia (2016)"
description: "Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con dat…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/metadata.json"
    title: "Metadatos de geonode:lineas_at_db67be2b en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red eléctrica de alta tensión en Bolivia (2016)"
    alt_label:
      - "geonode:lineas_at_db67be2b"
      - "geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 232821
      sha256: "6959a51e6c34f2c323bcc9459e4e31d47febb8b08cb7e137afdc7219c67c40dd"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 570931
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 71928
      sha256: "7aa5ef158fc099847d30504a69e84c608b8ea62e6e5713c5642e6221e20108b7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.041588, -22.067461, -62.715684, -14.340621]
---

# Red eléctrica de alta tensión en Bolivia (2016)

Información geográfica de la distribución espacial de la red eléctrica de alta tensión para el suministro de energía en Bolivia, representado en tres categorías de distinto color rojo 69, azul 115 y verde 230 en KV . Elaborado por la Autoridad de fiscalización y control de electricidad (AE) con datos actualizados a marzo del año 2016 a escala 1:4500000.

## Ficha técnica

- **Capa original:** `geonode:lineas_at_db67be2b`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 337
- **Extensión WGS84:** `[-69.041588, -22.067461, -62.715684, -14.340621]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_lineas_at_db67be2b`).
[^metadata]: Metadatos de geonode:lineas_at_db67be2b en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_lineas_at_db67be2b/datapackage.json`).
