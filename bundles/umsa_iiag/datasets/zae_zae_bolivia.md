---
type: "Dataset"
title: "zaebol"
description: "Capa vectorial ZAE:ZAE Bolivia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "umsa_iiag"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_zae_zae_bolivia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_zae_zae_bolivia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/metadata.json"
    title: "Metadatos de ZAE:ZAE Bolivia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "zaebol"
    alt_label:
      - "ZAE:ZAE Bolivia"
      - "geodatosbolivia_umsa_iiag_zae_zae_bolivia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zae_zae_bolivia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 8288087
      sha256: "7fda8260fac045469f02e03e189fcf43ccced85905b9906e4de73fa56cb7e886"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zae_zae_bolivia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 25408996
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_zae_zae_bolivia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3992304
      sha256: "2e97b86aeffaca22ccb49435545e8ffdfdf4dfe80cd7a897ed467038b67ce6a6"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/umsa_iiag.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.640522, -22.908049, -57.452178, -9.654648]
---

# zaebol

Capa vectorial ZAE:ZAE Bolivia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `ZAE:ZAE Bolivia`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_zae_zae_bolivia`](https://archive.org/details/geodatosbolivia_umsa_iiag_zae_zae_bolivia)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 20
- **Extensión WGS84:** `[-69.640522, -22.908049, -57.452178, -9.654648]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_zae_zae_bolivia) (`https://archive.org/details/geodatosbolivia_umsa_iiag_zae_zae_bolivia`).
[^metadata]: Metadatos de ZAE:ZAE Bolivia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/zae_zae_bolivia/datapackage.json`).
