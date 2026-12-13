---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Mancomunidad CAINE"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios de la Cuenca del Caine. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "mmaya_siarh_2"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caine"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caine)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/metadata.json"
    title: "Metadatos de geonode:caine en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Mancomunidad CAINE"
    alt_label:
      - "geonode:caine"
      - "geodatosbolivia_mmaya_siarh_2_geonode_caine"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caine/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 260877
      sha256: "ac154296cd5069a6cd1c8cd8e96a0d53ebc2c38b3ee95f6ddd95e5d0ef85441a"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caine/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 667738
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_caine/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 84715
      sha256: "b15ce3465776e5aa95b8834f69e317e48e2b5b1bdd5ada9c7fd80aba2a369fe4"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/mmaya_siarh_2.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.530048, -18.985797, -65.221934, -17.472284]
---

# Plan Director Cuenca Rio Grande - Mancomunidad CAINE

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios de la Cuenca del Caine. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:caine`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_caine`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caine)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-66.530048, -18.985797, -65.221934, -17.472284]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_caine) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_caine`).
[^metadata]: Metadatos de geonode:caine en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_caine/datapackage.json`).
