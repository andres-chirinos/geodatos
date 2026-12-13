---
type: "Dataset"
title: "Mapa de saldo de precipitacion menos evapotranspiración de los valles interandinos del departamento de La Paz_ 2000"
description: "Este mapa muestra el saldo de precipitación menos evapotranspiración de los valles interandinos de La Paz, representando el excedente de agua generado, cuyo almacenamiento es útil en época seca. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandino…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/metadata.json"
    title: "Metadatos de geonode:lp_vi_precipitacion_etp2000 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Mapa de saldo de precipitacion menos evapotranspiración de los valles interandinos del departamento de La Paz_ 2000"
    alt_label:
      - "geonode:lp_vi_precipitacion_etp2000"
      - "geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 92080
      sha256: "c11ae9c2d5ffd78ecca62050a0413e6126e0da2d75d36a19513c700269fe93eb"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 169888
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 62051
      sha256: "e1df5b17ac54a715ba26cfa15c0afade1307bf7b7e38921a521f420026e1833c"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.241655, -17.637734, -66.764239, -14.454931]
---

# Mapa de saldo de precipitacion menos evapotranspiración de los valles interandinos del departamento de La Paz_ 2000

Este mapa muestra el saldo de precipitación menos evapotranspiración de los valles interandinos de La Paz, representando el excedente de agua generado, cuyo almacenamiento es útil en época seca. Producido por el proyecto ZONISIG (Zonificacion Agroecológica y Socioeconomica de los Valles Interandinos de La Paz) y convenios de cooperación en el año 2000, a escala 1:25000.

## Ficha técnica

- **Capa original:** `geonode:lp_vi_precipitacion_etp2000`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.241655, -17.637734, -66.764239, -14.454931]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_lp_vi_precipitacion_etp2000`).
[^metadata]: Metadatos de geonode:lp_vi_precipitacion_etp2000 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_lp_vi_precipitacion_etp2000/datapackage.json`).
