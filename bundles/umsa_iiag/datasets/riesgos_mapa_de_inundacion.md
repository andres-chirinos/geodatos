---
type: "Dataset"
title: "Inundacion"
description: "Capa vectorial Riesgos:Mapa de Inundacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org."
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
    resource: "https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion"
    title: "Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/metadata.json"
    title: "Metadatos de Riesgos:Mapa de Inundacion en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-06-07T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Inundacion"
    alt_label:
      - "Riesgos:Mapa de Inundacion"
      - "geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 2241757
      sha256: "68dc672b350b124a1878023f5cb298fa3618709f1e415cf986235d612b692805"
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 4925452
    - ref: "https://archive.org/download/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 410154
      sha256: "ed89abb9e01b8a15034646682b710fd6ad879f8b2cb57d261ad88cd75a2fd23f"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/collection.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/datapackage.json"
      format: "application/json"
      publisher:
        name: "Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.57051, -22.908497, -57.690062, -10.326249]
---

# Inundacion

Capa vectorial Riesgos:Mapa de Inundacion de Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA) archivada en Archive.org.

## Ficha técnica

- **Capa original:** `Riesgos:Mapa de Inundacion`[^metadata]
- **Fuente:** [Geoportal del Instituto de Investigaciones y Aplicaciones Geomáticas (IIAG) de la Universidad Mayor de San Andrés (UMSA)](../services/umsa_iiag.md)
- **Ítem Archive.org:** [`geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion`](https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion)[^archive]
- **Fecha de archivado:** `2026-06-07`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-69.57051, -22.908497, -57.690062, -10.326249]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion) (`https://archive.org/details/geodatosbolivia_umsa_iiag_riesgos_mapa_de_inundacion`).
[^metadata]: Metadatos de Riesgos:Mapa de Inundacion en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/umsa_iiag/riesgos_mapa_de_inundacion/datapackage.json`).
