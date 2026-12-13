---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Microcuenca"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra las Micro Cuencas de rio Pampa Huari elaborados por metodología PFAFSTETTER."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/metadata.json"
    title: "Metadatos de geonode:micro_cuencas_pampahuari_051118 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Microcuenca"
    alt_label:
      - "geonode:micro_cuencas_pampahuari_051118"
      - "geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 533531
      sha256: "97542b6fac48cc306101620de1c28859bd0a8adf52a858f990dea5e1b41573c6"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 1615779
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 178116
      sha256: "912c60e2fbf13a5cf2411b2ef71f091f6608d82239c181fc870fa657c84b2415"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – Microcuenca

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari). Muestra las Micro Cuencas de rio Pampa Huari elaborados por  metodología PFAFSTETTER.

## Ficha técnica

- **Capa original:** `geonode:micro_cuencas_pampahuari_051118`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 49
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_micro_cuencas_pampahuari_051118`).
[^metadata]: Metadatos de geonode:micro_cuencas_pampahuari_051118 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_micro_cuencas_pampahuari_051118/datapackage.json`).
