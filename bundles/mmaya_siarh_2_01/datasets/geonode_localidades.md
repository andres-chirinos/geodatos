---
type: "Dataset"
title: "Plan Director Cuenca Rio Grande -Localidades"
description: "PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de la ubicación de las localidades en el área del Plan Director de la Cuenca del Río Grande."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/metadata.json"
    title: "Metadatos de geonode:localidades en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Rio Grande -Localidades"
    alt_label:
      - "geonode:localidades"
      - "geodatosbolivia_mmaya_siarh_2_geonode_localidades"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 842205
      sha256: "b68ed65955d2ce56ee06fb5fdeebf200275581fbf97b59d7dc8fd946769b203e"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 9152466
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_localidades/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 402274
      sha256: "cd7d4c6b8559a0755fce0bc8a2315d5284e1714ef802ca594997f6581f49d919"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-66.883558, -20.081299, -62.515418, -16.351886]
---

# Plan Director Cuenca Rio Grande -Localidades

PDCRG (Plan Director de la Cuenca Río Grande). Cobertura con información georreferenciada de la ubicación de las localidades en el área del Plan Director de la Cuenca del Río Grande.

## Ficha técnica

- **Capa original:** `geonode:localidades`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_localidades`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 12179
- **Extensión WGS84:** `[-66.883558, -20.081299, -62.515418, -16.351886]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_localidades) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_localidades`).
[^metadata]: Metadatos de geonode:localidades en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_localidades/datapackage.json`).
