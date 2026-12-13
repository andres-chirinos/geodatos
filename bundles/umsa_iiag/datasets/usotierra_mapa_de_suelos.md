---
type: "Dataset"
title: "suelos"
description: "Capa vectorial UsoTierra:Mapa de Suelos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/metadata.json"
    title: "Metadatos de UsoTierra:Mapa de Suelos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "suelos"
    alt_label:
      - "UsoTierra:Mapa de Suelos"
      - "geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 264045
      sha256: "63ec75cc09f9000b1d03d65aae72fd77846bbe570779dc55668f73c151a8264c"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1247007
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 241653
      sha256: "5e5a48652e6469798414c2c55f59a94e62d6f5bda8c68e2e47560d0db0616f16"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.034304, -22.903343, -57.453504, -9.666244]
---

# suelos

Capa vectorial UsoTierra:Mapa de Suelos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `UsoTierra:Mapa de Suelos`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos`](https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 222
- **Extensión WGS84:** `[-70.034304, -22.903343, -57.453504, -9.666244]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos) (`https://archive.org/details/geodatosbolivia_umsa_iiag_usotierra_mapa_de_suelos`).
[^metadata]: Metadatos de UsoTierra:Mapa de Suelos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/usotierra_mapa_de_suelos/datapackage.json`).
