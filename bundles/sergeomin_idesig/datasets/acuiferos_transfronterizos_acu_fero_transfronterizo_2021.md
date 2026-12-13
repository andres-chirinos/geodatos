---
type: "Dataset"
title: "ACUÍFERO_TRANSFRONTERIZO_2021"
description: "Capa vectorial acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021 de Catálogo IDESIG de Sergeomin archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "sergeomin_idesig"
  - "geoparquet"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021"
    title: "Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/metadata.json"
    title: "Metadatos de acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-11-05T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "ACUÍFERO_TRANSFRONTERIZO_2021"
    alt_label:
      - "acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021"
      - "geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5725230
      sha256: "ee312bde07a40d0cf8a2641086d8ee81efcd915a9532c0380541ec9fd87c1552"
    - ref: "https://archive.org/download/geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12025561
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/sergeomin_idesig.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/collection.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/datapackage.json"
      format: "application/json"
      publisher:
        name: "Catálogo IDESIG de Sergeomin"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-78.194825, -27.007726, -49.795312, 10.524965]
---

# ACUÍFERO_TRANSFRONTERIZO_2021

Capa vectorial acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021 de Catálogo IDESIG de Sergeomin archivada en Archive.org.

## Ficha técnica

- **Capa original:** `acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021`[^metadata]
- **Fuente:** [Catálogo IDESIG de Sergeomin](../services/sergeomin_idesig.md)
- **Ítem Archive.org:** [`geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021`](https://archive.org/details/geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021)[^archive]
- **Fecha de archivado:** `2026-11-05`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-78.194825, -27.007726, -49.795312, 10.524965]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021) (`https://archive.org/details/geodatosbolivia_sergeomin_idesig_acuiferos_transfronterizos_acu_fero_transfronterizo_2021`).
[^metadata]: Metadatos de acuiferos_transfronterizos:ACUÍFERO_TRANSFRONTERIZO_2021 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/sergeomin_idesig/acuiferos_transfronterizos_acu_fero_transfronterizo_2021/datapackage.json`).
