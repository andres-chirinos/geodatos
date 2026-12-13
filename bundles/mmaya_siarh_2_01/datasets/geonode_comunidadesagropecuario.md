---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Comunidades Agropecuarios"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las comunidades agropecuarios, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/metadata.json"
    title: "Metadatos de geonode:comunidadesagropecuario en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Comunidades Agropecuarios"
    alt_label:
      - "geonode:comunidadesagropecuario"
      - "geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 37894
      sha256: "ed025e5393705e4ffc6fb0779fc8c749bec3fcb5cabef4b08efb3006fcbd91dd"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 173284
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 44843
      sha256: "bbd70ebb17586ec690615bb61a9feed428220d45af883f436186d11b9dbe4ec3"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.743141, -18.714978, -64.121849, -17.528432]
---

# Plan Director Cuenca Río Mizque - Comunidades Agropecuarios

PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion y la información relevante de las comunidades agropecuarios, en el marco del Plan Director de la Cuenca Río Mizque.

## Ficha técnica

- **Capa original:** `geonode:comunidadesagropecuario`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 629
- **Extensión WGS84:** `[-65.743141, -18.714978, -64.121849, -17.528432]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_comunidadesagropecuario`).
[^metadata]: Metadatos de geonode:comunidadesagropecuario en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_comunidadesagropecuario/datapackage.json`).
