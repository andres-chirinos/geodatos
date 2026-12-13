---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Erosión Eólica"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la información relevante de las áreas con erosión eólica, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/metadata.json"
    title: "Metadatos de geonode:r_eolico_ultimo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Erosión Eólica"
    alt_label:
      - "geonode:r_eolico_ultimo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 11694335
      sha256: "acc4230d5e8ae8052456d6604c0f172d762acdecf057ec55f53dec963d6efc1d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 29849735
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 4991681
      sha256: "4d8b361cd4af205debdbc413ca1965f6555b60db35f87116206a741c21985740"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.063776, -20.015099, -66.343821, -17.134192]
---

# Plan Director Cuenca Lago Poopó - Erosión Eólica

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la información relevante de las áreas con erosión eólica, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:r_eolico_ultimo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 8
- **Extensión WGS84:** `[-68.063776, -20.015099, -66.343821, -17.134192]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_r_eolico_ultimo`).
[^metadata]: Metadatos de geonode:r_eolico_ultimo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_r_eolico_ultimo/datapackage.json`).
