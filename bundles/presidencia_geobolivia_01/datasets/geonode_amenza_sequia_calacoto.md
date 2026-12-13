---
type: "Dataset"
title: "amenza_sequia_calacoto"
description: "Capa vectorial geonode:amenza_sequia_calacoto de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/metadata.json"
    title: "Metadatos de geonode:amenza_sequia_calacoto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "amenza_sequia_calacoto"
    alt_label:
      - "geonode:amenza_sequia_calacoto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 32387
      sha256: "cb54d5323332d6a911d00edd397ab3b10563f3cd84917d61ad0bdae35cc2dc20"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 58593
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40981
      sha256: "20b60f0380cc998095960abfb1e1d7c5b885a2f91910803ed9b58c705cfb90b5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172522, -18.050041, -68.393402, -17.143467]
---

# amenza_sequia_calacoto

Capa vectorial geonode:amenza_sequia_calacoto de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:amenza_sequia_calacoto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-69.172522, -18.050041, -68.393402, -17.143467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_sequia_calacoto`).
[^metadata]: Metadatos de geonode:amenza_sequia_calacoto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_sequia_calacoto/datapackage.json`).
