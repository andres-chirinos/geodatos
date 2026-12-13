---
type: "Dataset"
title: "municipios"
description: "Capa vectorial limites:municipios de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_limites_municipios"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_limites_municipios)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/metadata.json"
    title: "Metadatos de limites:municipios en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "municipios"
    alt_label:
      - "limites:municipios"
      - "geodatosbolivia_umsa_iiag_limites_municipios"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_municipios/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6980601
      sha256: "4887575f38ecad1a2fffd1d120b564e3cee32b41f011df857533769fd89f81cb"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_municipios/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23425911
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_limites_municipios/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1771280
      sha256: "c967d6199f47b208cb063828c532d2c4b8652ff213d235107a112bbebb3152d7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.454434, -9.669633]
---

# municipios

Capa vectorial limites:municipios de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `limites:municipios`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_limites_municipios`](https://archive.org/details/geodatosbolivia_umsa_iiag_limites_municipios)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 346
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.454434, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_limites_municipios) (`https://archive.org/details/geodatosbolivia_umsa_iiag_limites_municipios`).
[^metadata]: Metadatos de limites:municipios en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/limites_municipios/datapackage.json`).
