---
type: "Dataset"
title: "Plan Director Cuenca Río Guadalquivir - Predios Titulados"
description: "PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la Cobertura de Predios Titulados producto del saneamiento agrario ubicados dentro de la cuenca del Rio Guadalquivir. Trabajado en base a datos proporcionados por el Instituto Nal. de Reforma Agraria."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/metadata.json"
    title: "Metadatos de geonode:predios_titulados en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Guadalquivir - Predios Titulados"
    alt_label:
      - "geonode:predios_titulados"
      - "geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 31567566
      sha256: "3a6d152048c96503192151e4a784dc189059808af16f450a1c317785e59d091f"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 79696056
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 7739514
      sha256: "6698c8921788b1dac2920c2a24b06889e162c21593fcfbc5803b51600549eab5"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.105016, -22.121245, -64.378599, -21.181664]
---

# Plan Director Cuenca Río Guadalquivir - Predios Titulados

PDCRGu (Plan Director de la Cuenca Río Guadalquivir). Muestra la Cobertura de Predios Titulados producto del saneamiento agrario ubicados dentro de la cuenca del Rio Guadalquivir. Trabajado en base a datos proporcionados por el Instituto Nal. de Reforma Agraria.

## Ficha técnica

- **Capa original:** `geonode:predios_titulados`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 25979
- **Extensión WGS84:** `[-65.105016, -22.121245, -64.378599, -21.181664]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_predios_titulados`).
[^metadata]: Metadatos de geonode:predios_titulados en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_predios_titulados/datapackage.json`).
