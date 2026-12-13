---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Mancomunidad Cono Sur"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios del cono sur. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/metadata.json"
    title: "Metadatos de geonode:mancomunidad_cono_sur en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Mancomunidad Cono Sur"
    alt_label:
      - "geonode:mancomunidad_cono_sur"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 348079
      sha256: "32c1383a86c72fd8fee86ae1cbf96275f5d96347868784b997f9efa5f35d3761"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 955011
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 99583
      sha256: "935cc2bfd02da60f77d309c67613df5b72b0c403c1057ebe8c24ece119cdf8b6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.856611, -18.682883, -64.27749, -17.111399]
---

# Plan Director Cuenca Rio Grande - Mancomunidad Cono Sur

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios del cono sur. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:mancomunidad_cono_sur`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12
- **Extensión WGS84:** `[-65.856611, -18.682883, -64.27749, -17.111399]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_cono_sur`).
[^metadata]: Metadatos de geonode:mancomunidad_cono_sur en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_cono_sur/datapackage.json`).
