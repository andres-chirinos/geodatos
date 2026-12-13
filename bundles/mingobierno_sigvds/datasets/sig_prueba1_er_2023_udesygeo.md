---
type: "Dataset"
title: "ER_2023_UDESYgeo"
description: "Capa vectorial SIG_PRUEBA1:ER_2023_UDESYgeo de SIG-VDS en Gobierno archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mingobierno_sigvds"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:ER_2023_UDESYgeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ER_2023_UDESYgeo"
    alt_label:
      - "SIG_PRUEBA1:ER_2023_UDESYgeo"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 948188
      sha256: "63819747815814066cf67cd3595ba1dd308a140d2a39e92fc0ccdea508c1cddd"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6468810
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mingobierno_sigvds.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.628448, -16.44465, -66.598367, -13.572988]
---

# ER_2023_UDESYgeo

Capa vectorial SIG_PRUEBA1:ER_2023_UDESYgeo de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:ER_2023_UDESYgeo`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 5256
- **Extensión WGS84:** `[-68.628448, -16.44465, -66.598367, -13.572988]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udesygeo`).
[^metadata]: Metadatos de SIG_PRUEBA1:ER_2023_UDESYgeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udesygeo/datapackage.json`).
