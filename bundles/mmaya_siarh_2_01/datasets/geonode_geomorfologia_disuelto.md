---
type: "Dataset"
title: "Plan Director Cuenca Río Pampa Huari – Geomorfologia"
description: "PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones geomorfológicas en la cuenca de rio pampa huari como unidades de origen aluviales-material aluvial, presentes en cauces de ríos actuales."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/metadata.json"
    title: "Metadatos de geonode:geomorfologia_disuelto en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Pampa Huari – Geomorfologia"
    alt_label:
      - "geonode:geomorfologia_disuelto"
      - "geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 87269
      sha256: "16769e3786ba6a1a7c50274ef445631ba6304877ce289c5ba57ae3a5ac6c076f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 243509
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99520
      sha256: "3d7a47fc790737def57042c5f08bd47d03bba85b5aaf7c0b92b67a2282b7e8b9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.187806, -19.73484, -65.639033, -19.294271]
---

# Plan Director Cuenca Río Pampa Huari – Geomorfologia

PDCRPH (Plan Director de la Cuenca Rio Pampa Huari) Describe las formaciones geomorfológicas en la cuenca de rio pampa huari como unidades de origen aluviales-material aluvial, presentes en cauces de ríos actuales.

## Ficha técnica

- **Capa original:** `geonode:geomorfologia_disuelto`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 7
- **Extensión WGS84:** `[-66.187806, -19.73484, -65.639033, -19.294271]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_geomorfologia_disuelto`).
[^metadata]: Metadatos de geonode:geomorfologia_disuelto en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_geomorfologia_disuelto/datapackage.json`).
