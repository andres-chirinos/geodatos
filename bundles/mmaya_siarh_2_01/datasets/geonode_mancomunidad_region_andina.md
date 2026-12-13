---
type: "Dataset"
title: "Plan Director Cuenca Río Grande - Mancomunidad Region Andina"
description: "PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios de la Region Andina. Información provista en el marco del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/metadata.json"
    title: "Metadatos de geonode:mancomunidad_region_andina en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Grande - Mancomunidad Region Andina"
    alt_label:
      - "geonode:mancomunidad_region_andina"
      - "geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 85259
      sha256: "4373f2ee0891b1df29aea892a9c4629d493de1ce95798495044240ef897096c0"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 259178
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 65963
      sha256: "685d620807ef2f645c7dad0e4e6323a4779459bed6a89a016bed682a21ca40e6"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.932678, -18.136404, -66.25079, -17.366829]
---

# Plan Director Cuenca Río Grande - Mancomunidad Region Andina

PDCRG (Plan Director de la Cuenca Rio Grande). Muestra la georreferenciación y la información demográfica relevante de los municipios que componen la Mancomunidad de Municipios de la Region Andina. Información provista en el marco del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:mancomunidad_region_andina`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 5
- **Extensión WGS84:** `[-66.932678, -18.136404, -66.25079, -17.366829]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_mancomunidad_region_andina`).
[^metadata]: Metadatos de geonode:mancomunidad_region_andina en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_mancomunidad_region_andina/datapackage.json`).
