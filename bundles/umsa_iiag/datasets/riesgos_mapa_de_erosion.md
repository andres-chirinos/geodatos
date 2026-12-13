---
type: "Dataset"
title: "MapaDeErosionDe1996"
description: "Capa vectorial Riesgos:Mapa de Erosion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/metadata.json"
    title: "Metadatos de Riesgos:Mapa de Erosion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "MapaDeErosionDe1996"
    alt_label:
      - "Riesgos:Mapa de Erosion"
      - "geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 763984
      sha256: "488fe9f6e9fadf12350dbc9f26d21188b41234ae242956291b4028bc69a87593"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2540046
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 352996
      sha256: "cdcf984b83e1b769d57c2c281fc9298dbd1f9412611f226264b278e56b2c82e7"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-70.040303, -22.917976, -57.697821, -14.759148]
---

# MapaDeErosionDe1996

Capa vectorial Riesgos:Mapa de Erosion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Mapa de Erosion`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 415
- **Extensión WGS84:** `[-70.040303, -22.917976, -57.697821, -14.759148]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_erosion`).
[^metadata]: Metadatos de Riesgos:Mapa de Erosion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_erosion/datapackage.json`).
