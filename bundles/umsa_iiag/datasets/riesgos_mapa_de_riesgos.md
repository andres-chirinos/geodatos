---
type: "Dataset"
title: "Riesgos"
description: "Capa vectorial Riesgos:Mapa de Riesgos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/metadata.json"
    title: "Metadatos de Riesgos:Mapa de Riesgos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Riesgos"
    alt_label:
      - "Riesgos:Mapa de Riesgos"
      - "geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 3078944
      sha256: "f70dd9462068a2c6665316e1547d644bc846df365cc16da09bb72b35745d06f9"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 8222480
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1036106
      sha256: "06653bbcea50f7b35b7438c3c7d4d1242128ef55a18984a2bb9c84be1b70bcca"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.62049, -22.892281, -57.589981, -10.527921]
---

# Riesgos

Capa vectorial Riesgos:Mapa de Riesgos de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Mapa de Riesgos`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 3
- **Extensión WGS84:** `[-69.62049, -22.892281, -57.589981, -10.527921]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_riesgos`).
[^metadata]: Metadatos de Riesgos:Mapa de Riesgos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_riesgos/datapackage.json`).
