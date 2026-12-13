---
type: "Dataset"
title: "Isotermas, temperatura media anual (2000)"
description: "Información geoespacial del comportamiento de la temperatura media anual del país, representado a través de isotermas que son lineas imaginarias que muestran el comportamiento térmico de determinados espacios geográficos. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/metadata.json"
    title: "Metadatos de geonode:ucr_isotermas30_ca8894da en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Isotermas, temperatura media anual (2000)"
    alt_label:
      - "geonode:ucr_isotermas30_ca8894da"
      - "geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 62454
      sha256: "f570fa64fcf165410315843ab018b24ba2ab9eda763ff8d6bd06a477dbdd7346"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117550
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53533
      sha256: "11d12b0d6d84dfb9d6102dc963d79b8b86bbb7dc0b3e2714f428a1018d59f475"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.591809, -22.88667, -57.869075, -10.324897]
---

# Isotermas, temperatura media anual (2000)

Información geoespacial del comportamiento de la temperatura media anual del país, representado a través de isotermas que son lineas imaginarias que muestran el comportamiento térmico de determinados espacios geográficos. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2000 con un periodo de retorno de 30 años a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_isotermas30_ca8894da`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.591809, -22.88667, -57.869075, -10.324897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_ucr_isotermas30_ca8894da`).
[^metadata]: Metadatos de geonode:ucr_isotermas30_ca8894da en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_ucr_isotermas30_ca8894da/datapackage.json`).
