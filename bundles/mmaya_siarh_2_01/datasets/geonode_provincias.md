---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Provincias"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de los municipios, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_provincias"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_provincias)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/metadata.json"
    title: "Metadatos de geonode:provincias en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Provincias"
    alt_label:
      - "geonode:provincias"
      - "geodatosbolivia_mmaya_siarh_2_geonode_provincias"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_provincias/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13769
      sha256: "f8852bd684567ae8e3431cca104df0bceb109160a376f89491636781d8bf6e45"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_provincias/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 23306
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_provincias/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 37895
      sha256: "56eb202d8c9146e1c144705a48bee795cbfcda9dcb094ef21137c7d6c75fe9cf"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.176024, -19.218111, -63.524059, -15.934392]
---

# Plan Director Cuenca Río Mizque - Provincias

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la georreferenciación y la información relevante de los municipios, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:provincias`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_provincias`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_provincias)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-66.176024, -19.218111, -63.524059, -15.934392]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_provincias) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_provincias`).
[^metadata]: Metadatos de geonode:provincias en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_provincias/datapackage.json`).
