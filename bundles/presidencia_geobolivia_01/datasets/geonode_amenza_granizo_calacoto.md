---
type: "Dataset"
title: "amenza_granizo_calacoto"
description: "Capa vectorial geonode:amenza_granizo_calacoto de GeoBolivia en Presidencia archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/metadata.json"
    title: "Metadatos de geonode:amenza_granizo_calacoto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "amenza_granizo_calacoto"
    alt_label:
      - "geonode:amenza_granizo_calacoto"
      - "geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31242
      sha256: "b876a692023ae7477556e558f462eefcb088f08890ec8c0b487eeca93b20e461"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 61003
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 40862
      sha256: "69898858eed4a2ab46310a95d7d89274509ed58fe0668a82deb9b1d7b40bd35b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.172522, -18.050041, -68.393402, -17.143467]
---

# amenza_granizo_calacoto

Capa vectorial geonode:amenza_granizo_calacoto de GeoBolivia en Presidencia archivada en Archive.org.

## Ficha técnica

- **Capa original:** `geonode:amenza_granizo_calacoto`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto)[^archive]
- **Fecha de archivado:** `2026-08-30`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-69.172522, -18.050041, -68.393402, -17.143467]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_amenza_granizo_calacoto`).
[^metadata]: Metadatos de geonode:amenza_granizo_calacoto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_amenza_granizo_calacoto/datapackage.json`).
