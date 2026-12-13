---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Pasivos Ambientales"
description: "PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de los Pasivos Ambientales (2005 - 2008) ubicadas en el área del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/metadata.json"
    title: "Metadatos de geonode:pasivos_ambientales_2005_2008 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Pasivos Ambientales"
    alt_label:
      - "geonode:pasivos_ambientales_2005_2008"
      - "geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6801
      sha256: "4b3c9ee6044b2994efcc322586ba6500c03500b3f19aed740c061e55ae1dce41"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 28649
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 23645
      sha256: "497bc2965cd016a0027bdb39f30a58c051a0f308cdad48cd050d833ce0854ec6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.784814, -18.681183, -66.375744, -18.075719]
---

# Plan Director Cuenca Rio Grande - Pasivos Ambientales

PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de los Pasivos Ambientales (2005 - 2008) ubicadas en el área del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:pasivos_ambientales_2005_2008`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 113
- **Extensión WGS84:** `[-66.784814, -18.681183, -66.375744, -18.075719]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_pasivos_ambientales_2005_2008`).
[^metadata]: Metadatos de geonode:pasivos_ambientales_2005_2008 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_pasivos_ambientales_2005_2008/datapackage.json`).
