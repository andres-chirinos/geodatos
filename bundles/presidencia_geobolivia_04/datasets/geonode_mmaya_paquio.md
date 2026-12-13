---
type: "Dataset"
title: "Reserva Ecológica Paquió - GAM Roboré"
description: "Información geográfica de la Reserva Ecológica Paquio, creada mediante Ley Municipal Nº 059/2017 de fecha 22 de diciembre de 2017. Ubicada en la jurisdicción del municipio de Roboré del departamento de Santa Cruz."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/metadata.json"
    title: "Metadatos de geonode:mmaya_paquio en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Reserva Ecológica Paquió - GAM Roboré"
    alt_label:
      - "geonode:mmaya_paquio"
      - "geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5638
      sha256: "345d11d1e811ec4729b3bc9545b6a964076f7d734311c4a6e9979b14634881bd"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2553
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 19640
      sha256: "275c2e857c0d4b5dfe5eb6311387298876b9b67d078c4b68874d2064159b790f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-59.577967, -18.176925, -59.228883, -18.030317]
---

# Reserva Ecológica Paquió - GAM Roboré

Información geográfica de la Reserva Ecológica Paquio, creada mediante Ley Municipal Nº 059/2017 de fecha 22 de diciembre de 2017. Ubicada en la jurisdicción del municipio de Roboré del departamento de Santa Cruz.

## Ficha técnica

- **Capa original:** `geonode:mmaya_paquio`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:32721`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-59.577967, -18.176925, -59.228883, -18.030317]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_mmaya_paquio`).
[^metadata]: Metadatos de geonode:mmaya_paquio en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_mmaya_paquio/datapackage.json`).
