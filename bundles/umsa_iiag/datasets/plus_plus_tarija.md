---
type: "Dataset"
title: "Plus_tja_dpa"
description: "Capa vectorial plus:Plus Tarija de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_tarija"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_tarija)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/metadata.json"
    title: "Metadatos de plus:Plus Tarija en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plus_tja_dpa"
    alt_label:
      - "plus:Plus Tarija"
      - "geodatosbolivia_umsa_iiag_plus_plus_tarija"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_tarija/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 826775
      sha256: "f8284dda3637fe152dc10b2b57accd464f7660c79a33f56c47a723e348b99ab2"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_tarija/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2796677
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_plus_plus_tarija/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 377227
      sha256: "f776c5893c8da01bdc33908082067eee9baec66c5fae932c54d6ac0be957c08b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.418067, -22.882144, -62.260936, -20.886504]
---

# Plus_tja_dpa

Capa vectorial plus:Plus Tarija de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `plus:Plus Tarija`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_plus_plus_tarija`](https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_tarija)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 529
- **Extensión WGS84:** `[-65.418067, -22.882144, -62.260936, -20.886504]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_plus_plus_tarija) (`https://archive.org/details/geodatosbolivia_umsa_iiag_plus_plus_tarija`).
[^metadata]: Metadatos de plus:Plus Tarija en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/plus_plus_tarija/datapackage.json`).
