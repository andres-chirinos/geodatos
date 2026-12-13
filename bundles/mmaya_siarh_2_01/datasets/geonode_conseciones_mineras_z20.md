---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Concesiones Mineras"
description: "PDCR_G (Plan Director Cuenca Río Guadalquivir) Muestra las Coberturas de Concesiones Mineras de SERGEOTECMIN."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/metadata.json"
    title: "Metadatos de geonode:conseciones_mineras_z20 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Concesiones Mineras"
    alt_label:
      - "geonode:conseciones_mineras_z20"
      - "geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6012
      sha256: "f0d0f7c431379e5b85502c71aaf3c5d0f69eccdcb7541e68aa635d860b263b02"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 7215
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21715
      sha256: "0fa80e4398244ef1a264bb4cf69c02c22ce367c037915dc184b4ea459fdb356e"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.805441, -21.623071, -64.467165, -21.413875]
---

# Plan Director Cuenca Río Guadalquivir - Concesiones Mineras

PDCR_G (Plan Director Cuenca Río Guadalquivir) Muestra las Coberturas de Concesiones Mineras de SERGEOTECMIN.

## Ficha técnica

- **Capa original:** `geonode:conseciones_mineras_z20`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-64.805441, -21.623071, -64.467165, -21.413875]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_conseciones_mineras_z20`).
[^metadata]: Metadatos de geonode:conseciones_mineras_z20 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_conseciones_mineras_z20/datapackage.json`).
