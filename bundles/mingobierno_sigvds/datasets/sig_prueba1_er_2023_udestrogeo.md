---
type: "Dataset"
title: "ER_2023_UDESTROgeo"
description: "Capa vectorial SIG_PRUEBA1:ER_2023_UDESTROgeo de SIG-VDS en Gobierno archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mingobierno_sigvds"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:ER_2023_UDESTROgeo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ER_2023_UDESTROgeo"
    alt_label:
      - "SIG_PRUEBA1:ER_2023_UDESTROgeo"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5004364
      sha256: "293c44156786de5fbd84045de0cb03e051115d456d833b5e4f7f4cc7d44c2509"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 36279709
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.752784, -17.790888, -63.499588, -16.440807]
---

# ER_2023_UDESTROgeo

Capa vectorial SIG_PRUEBA1:ER_2023_UDESTROgeo de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:ER_2023_UDESTROgeo`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 42183
- **Extensión WGS84:** `[-65.752784, -17.790888, -63.499588, -16.440807]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_er_2023_udestrogeo`).
[^metadata]: Metadatos de SIG_PRUEBA1:ER_2023_UDESTROgeo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_er_2023_udestrogeo/datapackage.json`).
