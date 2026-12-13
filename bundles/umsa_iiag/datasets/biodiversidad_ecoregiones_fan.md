---
type: "Dataset"
title: "Ecoregiones_FAN"
description: "Capa vectorial Biodiversidad:Ecoregiones - FAN de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/metadata.json"
    title: "Metadatos de Biodiversidad:Ecoregiones - FAN en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Ecoregiones_FAN"
    alt_label:
      - "Biodiversidad:Ecoregiones - FAN"
      - "geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 15898050
      sha256: "a23ac0a105b3004fd72cdbddf39fa6d8361c5db77a479c44a75a7f88118569c8"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 54876258
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3519143
      sha256: "b8d0ea406eb8a5c794eb4119c1588184e0d1cb238d34701dc067d6f9a2c60678"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.649732, -22.902938, -57.45065, -9.665572]
---

# Ecoregiones_FAN

Capa vectorial Biodiversidad:Ecoregiones - FAN de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Biodiversidad:Ecoregiones - FAN`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan`](https://archive.org/details/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 24
- **Extensión WGS84:** `[-69.649732, -22.902938, -57.45065, -9.665572]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan) (`https://archive.org/details/geodatosbolivia_umsa_iiag_biodiversidad_ecoregiones_fan`).
[^metadata]: Metadatos de Biodiversidad:Ecoregiones - FAN en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/biodiversidad_ecoregiones_fan/datapackage.json`).
