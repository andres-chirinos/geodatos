---
type: "Dataset"
title: "Rios"
description: "Capa vectorial Hidrografia:Red Hidrografica de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/metadata.json"
    title: "Metadatos de Hidrografia:Red Hidrografica en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Rios"
    alt_label:
      - "Hidrografia:Red Hidrografica"
      - "geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 10478470
      sha256: "850bdd740109cced814a071cd484f70e9d0d2a0948182d9cbe4a99ec6d53a984"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28450330
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 3884915
      sha256: "254ffbd3785d309b21e31a4d9d7640de57bafcd4ff3f97638fc72c722f7c29e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.745082, -22.973689, -57.455618, -9.606006]
---

# Rios

Capa vectorial Hidrografia:Red Hidrografica de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Hidrografia:Red Hidrografica`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica`](https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 15559
- **Extensión WGS84:** `[-69.745082, -22.973689, -57.455618, -9.606006]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica) (`https://archive.org/details/geodatosbolivia_umsa_iiag_hidrografia_red_hidrografica`).
[^metadata]: Metadatos de Hidrografia:Red Hidrografica en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/hidrografia_red_hidrografica/datapackage.json`).
