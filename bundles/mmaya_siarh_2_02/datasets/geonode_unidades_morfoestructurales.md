---
type: "Dataset"
title: "Plan Director Cuenca Río Yapacaní - Unidades Morfoestructurales"
description: "PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra y la información relevante de unidades morfoestructurales, en el marco del Plan Director de la Cuenca del Río Yapacaní."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/metadata.json"
    title: "Metadatos de geonode:unidades_morfoestructurales en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Yapacaní - Unidades Morfoestructurales"
    alt_label:
      - "geonode:unidades_morfoestructurales"
      - "geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 492418
      sha256: "f74d6a1c7342b4a602266fea30ba37bac59029760d91c4f018083fcd0374acb3"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 905534
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 51675
      sha256: "f99e4d8a91426c6f1ccbe45f34bc9dab119f7fd5e022f946f67a9ed236b0aa39"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-64.488274, -18.554223, -63.466015, -15.969997]
---

# Plan Director Cuenca Río Yapacaní - Unidades Morfoestructurales

PDCRY (Plan Director de la Cuenca Río Yapacaní). Muestra y la información relevante de unidades morfoestructurales, en el marco del Plan Director de la Cuenca del Río Yapacaní.

## Ficha técnica

- **Capa original:** `geonode:unidades_morfoestructurales`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 2
- **Extensión WGS84:** `[-64.488274, -18.554223, -63.466015, -15.969997]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_unidades_morfoestructurales`).
[^metadata]: Metadatos de geonode:unidades_morfoestructurales en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_unidades_morfoestructurales/datapackage.json`).
