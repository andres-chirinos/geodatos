---
type: "Dataset"
title: "r_municipios_vice_autonomias_2019"
description: "Capa vectorial SIG_PRUEBA1:r_municipios_vice_autonomias_2019 de SIG-VDS en Gobierno archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mingobierno_sigvds"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/metadata.json"
    title: "Metadatos de SIG_PRUEBA1:r_municipios_vice_autonomias_2019 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-09-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "r_municipios_vice_autonomias_2019"
    alt_label:
      - "SIG_PRUEBA1:r_municipios_vice_autonomias_2019"
      - "geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7056175
      sha256: "11e17e22ef03688e874d23d1b72da07027565d9e35fc29593b64f2147ffc03df"
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23629889
    - ref: "https://archive.org/download/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1791645
      sha256: "83736044a7ba0a7840b287a1e9fb3c201ca6dadfbac5dae516eaa11fa801c4b3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/collection.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/datapackage.json"
      format: "application/json"
      publisher:
        name: "SIG-VDS en Gobierno"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# r_municipios_vice_autonomias_2019

Capa vectorial SIG_PRUEBA1:r_municipios_vice_autonomias_2019 de SIG-VDS en Gobierno archivada en Archive.org.

## Ficha técnica

- **Capa original:** `SIG_PRUEBA1:r_municipios_vice_autonomias_2019`[^metadata]
- **Fuente:** [SIG-VDS en Gobierno](../services/mingobierno_sigvds.md)
- **Ítem Archive.org:** [`geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019`](https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019)[^archive]
- **Fecha de archivado:** `2026-09-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 346
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019) (`https://archive.org/details/geodatosbolivia_mingobierno_sigvds_sig_prueba1_r_municipios_vice_autonomias_2019`).
[^metadata]: Metadatos de SIG_PRUEBA1:r_municipios_vice_autonomias_2019 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mingobierno_sigvds/sig_prueba1_r_municipios_vice_autonomias_2019/datapackage.json`).
