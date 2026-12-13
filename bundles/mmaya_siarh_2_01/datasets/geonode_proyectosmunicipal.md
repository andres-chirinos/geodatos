---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Proyectos Municipales"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de los proyectos Municipales, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/metadata.json"
    title: "Metadatos de geonode:proyectosmunicipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Proyectos Municipales"
    alt_label:
      - "geonode:proyectosmunicipal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 18941
      sha256: "bc8a7576f7c45bd2a30896c05d97f5b8c962f6cbd1da982d9bf98d959d569f85"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 73679
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 39012
      sha256: "d5a5d79e34f5232ac7af7583d6a23610352b33116d57468519ddf3ea1e1cf9a0"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.738504, -18.714587, -64.140287, -17.537135]
---

# Plan Director Cuenca Río Mizque - Proyectos Municipales

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la ubicacion y la información relevante de los proyectos Municipales, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:proyectosmunicipal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 129
- **Extensión WGS84:** `[-65.738504, -18.714587, -64.140287, -17.537135]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_proyectosmunicipal`).
[^metadata]: Metadatos de geonode:proyectosmunicipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_proyectosmunicipal/datapackage.json`).
