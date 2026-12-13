---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande - Capitales Municipales"
description: "PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de la ubicación de las Capitales Municipales en el área del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/metadata.json"
    title: "Metadatos de geonode:capital_municipal en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande - Capitales Municipales"
    alt_label:
      - "geonode:capital_municipal"
      - "geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 13386
      sha256: "100c6019c8d03dc6eaca6730520e3c669d0db102451650062cc0e663ecb12f7e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 49057
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 42521
      sha256: "01ebbae90f4870e8a7bdd4ad9b3963017180ca6e7f1e9568cf28249b8b8da1b2"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.616445, -19.926035, -62.557225, -16.826297]
---

# Plan Director Cuenca Rio Grande - Capitales Municipales

PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de la ubicación de las Capitales Municipales en el área del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:capital_municipal`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 98
- **Extensión WGS84:** `[-66.616445, -19.926035, -62.557225, -16.826297]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_capital_municipal`).
[^metadata]: Metadatos de geonode:capital_municipal en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_capital_municipal/datapackage.json`).
