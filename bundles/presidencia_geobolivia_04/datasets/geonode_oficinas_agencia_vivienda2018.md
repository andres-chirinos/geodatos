---
type: "Dataset"
title: "Localización Oficinas de la Agencia Estatal de Vivienda_ Bolivia 2018"
description: "El mapa muestra la ubicación de las oficinas de la Agencia Estatal de Vivienda (AEVIVIENDA) en el territorio nacional. La AEVIVIENDA es una institución pública descentralizada y especializada en reducir el déficit habitacional, facilitando el derecho al acceso a una vivienda adecuada y asequible a…"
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/metadata.json"
    title: "Metadatos de geonode:oficinas_agencia_vivienda2018 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Localización Oficinas de la Agencia Estatal de Vivienda_ Bolivia 2018"
    alt_label:
      - "geonode:oficinas_agencia_vivienda2018"
      - "geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 4057
      sha256: "8c2f3c9f7570bac015faf66c788c6995d3b6dbb1dc5fc2fd05b4647aefe038c2"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3556
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21764
      sha256: "e4bb7f649da6c189d7ebf3fc048af22c5636ec8e99855dbbdd409620edd47596"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.76974, -21.53843, -63.21126, -11.03428]
---

# Localización Oficinas de la Agencia Estatal de Vivienda_ Bolivia 2018

El mapa muestra la ubicación de las oficinas de la Agencia Estatal de Vivienda (AEVIVIENDA) en el territorio nacional. La AEVIVIENDA es una institución pública descentralizada y especializada en reducir el déficit habitacional, facilitando el derecho al acceso a una vivienda adecuada y asequible a los hogares bolivianos, ejecutando programas integrales concurrentes que construyen equidad social y calidad de vida. Datos actualizados hasta junio del 2018.

## Ficha técnica

- **Capa original:** `geonode:oficinas_agencia_vivienda2018`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-68.76974, -21.53843, -63.21126, -11.03428]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_oficinas_agencia_vivienda2018`).
[^metadata]: Metadatos de geonode:oficinas_agencia_vivienda2018 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_oficinas_agencia_vivienda2018/datapackage.json`).
