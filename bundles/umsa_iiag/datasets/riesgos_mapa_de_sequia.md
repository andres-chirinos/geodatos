---
type: "Dataset"
title: "sequia"
description: "Capa vectorial Riesgos:Mapa de Sequia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/metadata.json"
    title: "Metadatos de Riesgos:Mapa de Sequia en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "sequia"
    alt_label:
      - "Riesgos:Mapa de Sequia"
      - "geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 405678
      sha256: "5d1861430ab1c43ba1a80f2b489cabf4f31469d3828996cea19fb67e549147f4"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1322032
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 200296
      sha256: "5cfd7b0bb0808d577fc8fb50325e62f8469b0eeea545604850e875c6711f8641"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.659742, -22.900303, -57.486952, -9.648293]
---

# sequia

Capa vectorial Riesgos:Mapa de Sequia de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Mapa de Sequia`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-69.659742, -22.900303, -57.486952, -9.648293]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_sequia`).
[^metadata]: Metadatos de Riesgos:Mapa de Sequia en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_sequia/datapackage.json`).
