---
type: "Dataset"
title: "Localización de puntos WIFI libre en el municipio de Santa Cruz de la Sierra 2017"
description: "Hay muchos lugares en Santa Cruz de la Sierra con WiFi libre, gracias a este mapa elaborado por un colectivo podrás encontrar el más cercano a tu ubicación, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/metadata.json"
    title: "Metadatos de geonode:wifi_libre_sc en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización de puntos WIFI libre en el municipio de Santa Cruz de la Sierra 2017"
    alt_label:
      - "geonode:wifi_libre_sc"
      - "geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3100
      sha256: "9cb66632671683093d645b4541e2c594116e99db8d8bac874763b036d8fde238"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4616
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 17764
      sha256: "1f9e1f4257906a955f8c3994f3c6f3dea3e88202a660db9909d6f8d2e9739945"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.221788, -17.798406, -63.147891, -17.754427]
---

# Localización de puntos WIFI libre en el municipio de Santa Cruz de la Sierra 2017

Hay muchos lugares en Santa Cruz de la Sierra con WiFi libre, gracias a este mapa elaborado por un colectivo podrás encontrar el más cercano a tu ubicación, información obtenida de la página web del Concejo Municipal de Santa Cruz de la Sierra, actualizados a julio 2017.

## Ficha técnica

- **Capa original:** `geonode:wifi_libre_sc`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 22
- **Extensión WGS84:** `[-63.221788, -17.798406, -63.147891, -17.754427]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_wifi_libre_sc`).
[^metadata]: Metadatos de geonode:wifi_libre_sc en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_wifi_libre_sc/datapackage.json`).
