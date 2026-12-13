---
type: "Dataset"
title: "Localización Casa de Cambios Ciudad de La Paz, Bolivia"
description: "El mapa muestra la localización de las diferentes casas de cambios que se hallan en la ciudad de Nuestra Señora de La Paz, este servicio esta relacionado con el tema de cambio monetario. Información obtenida del Gobierno Autónomo Municipal de La Paz, estos datos corresponden al año 2019."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/metadata.json"
    title: "Metadatos de geonode:casa_cambio_lpz_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Casa de Cambios Ciudad de La Paz, Bolivia"
    alt_label:
      - "geonode:casa_cambio_lpz_2019"
      - "geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5327
      sha256: "6f12bad2331ba96b80408e608332da4d37703c495277a6abf397e36025e945ca"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8332
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17978
      sha256: "9253d396683cc6968b6f843253e562178fb15b6dfa4f1aa236ef3d39fd7d4fd6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.140967, -16.509127, -68.124834, -16.488675]
---

# Localización Casa de Cambios Ciudad de La Paz, Bolivia

El mapa muestra la localización de las diferentes casas de cambios que se hallan en la ciudad de Nuestra Señora de La Paz, este servicio esta relacionado con el tema de cambio monetario. Información obtenida del Gobierno Autónomo Municipal de La Paz, estos datos corresponden al año 2019.

## Ficha técnica

- **Capa original:** `geonode:casa_cambio_lpz_2019`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 19
- **Extensión WGS84:** `[-68.140967, -16.509127, -68.124834, -16.488675]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_casa_cambio_lpz_2019`).
[^metadata]: Metadatos de geonode:casa_cambio_lpz_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_casa_cambio_lpz_2019/datapackage.json`).
