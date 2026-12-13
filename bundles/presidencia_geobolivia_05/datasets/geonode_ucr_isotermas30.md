---
type: "Dataset"
title: "Mapa de Isotermas_ temperatura media anual"
description: "El mapa muestra el comportamiento de la temperatura media anual del país, representado a través de isotermas que son lineas imaginarias que muestran el comportamiento térmico de determinados espacios geográficos. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Conti…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/metadata.json"
    title: "Metadatos de geonode:ucr_isotermas30 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de Isotermas_ temperatura media anual"
    alt_label:
      - "geonode:ucr_isotermas30"
      - "geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 64483
      sha256: "e3059cbb02294f2f4559d0887fecf13a99180f06346788e898dd0edd2a19804f"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 117397
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 53628
      sha256: "b388441ebd0366ab67e481fc7fd5573d37996b992fc3b97b02f0f274b473001c"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.591809, -22.88667, -57.869075, -10.324897]
---

# Mapa de Isotermas_ temperatura media anual

El mapa muestra el comportamiento de la temperatura media anual del país, representado a través de isotermas que son lineas imaginarias que muestran el comportamiento térmico de determinados espacios geográficos. Publicado en el Atlas de riesgo agropecuario y cambio climático por la Unidad de Contingencia Rural (UCR) con datos del Sistema Nacional de Seguridad Alimentaria Alerta Temprana - SINSAAT del año 2000 con un periodo de retorno de 30 años a escala 1:5500000.

## Ficha técnica

- **Capa original:** `geonode:ucr_isotermas30`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 18
- **Extensión WGS84:** `[-69.591809, -22.88667, -57.869075, -10.324897]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_ucr_isotermas30`).
[^metadata]: Metadatos de geonode:ucr_isotermas30 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_ucr_isotermas30/datapackage.json`).
