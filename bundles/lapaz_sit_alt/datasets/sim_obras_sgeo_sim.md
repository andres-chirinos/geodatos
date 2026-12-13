---
type: "Dataset"
title: "obras_sgeo_sim"
description: "Avance de obras SGEO y SIM"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "lapaz_sit_alt"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim"
    title: "Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/metadata.json"
    title: "Metadatos de sim:obras_sgeo_sim en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-05-30T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "obras_sgeo_sim"
    alt_label:
      - "sim:obras_sgeo_sim"
      - "geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 236686
      sha256: "f84edb4b5042883653b1cde27fb81efb2ae5ddae2465568ebb7732c8c0e71aec"
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 3077684
    - ref: "https://archive.org/download/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 66030
      sha256: "cfda5885cc10dc74707af0b9fc3085dc80348fcccffb0c982d7d7bab27116b6e"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/lapaz_sit_alt.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.170995, -16.597873, -67.658889, -15.67447]
---

# obras_sgeo_sim

Avance de obras SGEO y SIM

## Ficha técnica

- **Capa original:** `sim:obras_sgeo_sim`[^metadata]
- **Fuente:** [Sistema de Información Territorial del Gobierno Autónomo Municipal de La Paz (alternativo)](../services/lapaz_sit_alt.md)
- **Ítem Archive.org:** [`geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim`](https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim)[^archive]
- **Fecha de archivado:** `2026-05-30`
- **EPSG declarado:** `EPSG:32719`
- **Número de entidades:** 2162
- **Extensión WGS84:** `[-68.170995, -16.597873, -67.658889, -15.67447]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim) (`https://archive.org/details/geodatosbolivia_lapaz_sit_alt_sim_obras_sgeo_sim`).
[^metadata]: Metadatos de sim:obras_sgeo_sim en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/lapaz_sit_alt/sim_obras_sgeo_sim/datapackage.json`).
