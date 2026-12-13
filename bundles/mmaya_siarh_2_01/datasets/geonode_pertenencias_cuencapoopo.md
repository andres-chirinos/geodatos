---
type: "Dataset"
title: "Plan Director Cuenca Lago Poopó - Concesiones Mineras Pertenencias"
description: "PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de Concesiones Mineras Pertenencias, en el marco del Plan Director de la Cuenca del Lago Poopó."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/metadata.json"
    title: "Metadatos de geonode:pertenencias_cuencapoopo en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Lago Poopó - Concesiones Mineras Pertenencias"
    alt_label:
      - "geonode:pertenencias_cuencapoopo"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 162496
      sha256: "cd3d836c58c4d118f2248d16bceac71b2d7d998ce5f67d457dda432730371908"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 693031
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 130942
      sha256: "3adb92edd38ee9e2005e5842bb0c62f4ed32e2ea25aa9f27298380d70388722b"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-67.5847, -19.901185, -66.548992, -17.33496]
---

# Plan Director Cuenca Lago Poopó - Concesiones Mineras Pertenencias

PDCLP (Plan Director de la Cuenca Lago Poopó). Muestra la ubicación y la información relevante de Concesiones Mineras Pertenencias, en el marco del Plan Director de la Cuenca del Lago Poopó.

## Ficha técnica

- **Capa original:** `geonode:pertenencias_cuencapoopo`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 841
- **Extensión WGS84:** `[-67.5847, -19.901185, -66.548992, -17.33496]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pertenencias_cuencapoopo`).
[^metadata]: Metadatos de geonode:pertenencias_cuencapoopo en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pertenencias_cuencapoopo/datapackage.json`).
