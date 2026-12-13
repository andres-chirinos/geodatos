---
type: "Dataset"
title: "Plan Director Cuenca Rio Pampa Huari - Gradiente Atitudinal"
description: "PDCRPH (Plan DirectorCuenca Rio Pampa Huari) Describe la formación de la Gradiente Altitudinal en la cuenca de rio pampa huari de 3224m.s.n.m. hasta 5070 m.s.n.m. elaborado en base a DEM 12.5 m. (ALOS PALSAR)"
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_alt_200"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_alt_200)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/metadata.json"
    title: "Metadatos de geonode:alt_200 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Pampa Huari - Gradiente Atitudinal"
    alt_label:
      - "geonode:alt_200"
      - "geodatosbolivia_mmaya_siarh_2_geonode_alt_200"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_alt_200/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 417036
      sha256: "04fcaf685726c1d48a2811a2b5ead0b372a42396fe758b6c6abe39fc9ece2d88"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_alt_200/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1681268
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_alt_200/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 297087
      sha256: "c00bebfd5c7f3eef2a2683c09ab6bc5e3594def006d1540d2463937b194a3b45"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187866, -19.734895, -65.639043, -19.294345]
---

# Plan Director Cuenca Rio Pampa Huari - Gradiente Atitudinal

PDCRPH (Plan DirectorCuenca Rio Pampa Huari) Describe la formación de la Gradiente Altitudinal en la cuenca de rio pampa huari de 3224m.s.n.m. hasta 5070 m.s.n.m. elaborado en base a DEM 12.5 m. (ALOS PALSAR)

## Ficha técnica

- **Capa original:** `geonode:alt_200`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_alt_200`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_alt_200)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 10
- **Extensión WGS84:** `[-66.187866, -19.734895, -65.639043, -19.294345]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_alt_200) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_alt_200`).
[^metadata]: Metadatos de geonode:alt_200 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_alt_200/datapackage.json`).
