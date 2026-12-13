---
type: "Dataset"
title: "Cuenca TDPS"
description: "Muestra la ubicación y la información relevante del sistema hidrológico, compartido entre Perú y Bolivia el cual comprende cuatro cuencas principales: El Lago Titicaca (T), Río Desaguadero (D), Lago Poopó (P) y Salar de Coipasa (S)."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/metadata.json"
    title: "Metadatos de geonode:cuenca_tdps en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cuenca TDPS"
    alt_label:
      - "geonode:cuenca_tdps"
      - "geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 933202
      sha256: "a7ad3d6aca4ceb26cf77d014391e919928bda7af70a5896d41b603eac804ce9d"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1872844
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 77158
      sha256: "e669b90eb9c55c7399273b72684c0011dec2869efc9b25e2624ce8b5a4a7e929"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-71.118415, -20.229261, -66.343237, -14.057379]
---

# Cuenca TDPS

Muestra la ubicación y la información relevante del sistema hidrológico, compartido entre Perú y Bolivia el cual comprende cuatro cuencas principales:  El Lago Titicaca (T), Río Desaguadero (D), Lago Poopó (P) y Salar de Coipasa (S).

## Ficha técnica

- **Capa original:** `geonode:cuenca_tdps`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 1
- **Extensión WGS84:** `[-71.118415, -20.229261, -66.343237, -14.057379]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_cuenca_tdps`).
[^metadata]: Metadatos de geonode:cuenca_tdps en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_cuenca_tdps/datapackage.json`).
