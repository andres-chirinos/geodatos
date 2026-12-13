---
type: "Dataset"
title: "Plan Director Cuenca Río Mizque - Defensivos"
description: "PDCRM (Plan Director de la Cuenca Río Mizque). Muestra la ubicacion de la contrucion de defencivos para prevenir los riesgo de innundacion, en el marco del Plan Director de la Cuenca Río Mizque."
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
    resource: "https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_defensivos"
    title: "Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_defensivos)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/metadata.json"
    title: "Metadatos de geonode:defensivos en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-13T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Plan Director Cuenca Río Mizque - Defensivos"
    alt_label:
      - "geonode:defensivos"
      - "geodatosbolivia_mmaya_siarh_2_geonode_defensivos"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_defensivos/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6895
      sha256: "e7e97dca185aaa1bbe68cb52efc941e25321c261227bdbeaba6dea5b4fc861ef"
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_defensivos/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 10848
    - ref: "https://archive.org/download/geodatosbolivia_mmaya_siarh_2_geonode_defensivos/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 20828
      sha256: "6e7696b59ea5254b9a3ab3f69d813b599d26cf40bf3de50b3c8fadf1f7588e7a"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/collection.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/datapackage.json"
      format: "application/json"
      publisher:
        name: "Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-65.375862, -18.623108, -64.194553, -17.79325]
---

# Plan Director Cuenca Río Mizque - Defensivos

PDCRM (Plan Director de la Cuenca Río Mizque).  Muestra la ubicacion de la contrucion de defencivos para prevenir los riesgo de innundacion, en el marco del Plan Director de la Cuenca Río  Mizque.

## Ficha técnica

- **Capa original:** `geonode:defensivos`[^metadata]
- **Fuente:** [Infraestructura de Datos Espaciales del Sistema de Información Ambiental y de Recursos Hídricos (SIARH) (2)](../services/mmaya_siarh_2.md)
- **Ítem Archive.org:** [`geodatosbolivia_mmaya_siarh_2_geonode_defensivos`](https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_defensivos)[^archive]
- **Fecha de archivado:** `2026-04-13`
- **EPSG declarado:** `EPSG:32720`
- **Número de entidades:** 11
- **Extensión WGS84:** `[-65.375862, -18.623108, -64.194553, -17.79325]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_mmaya_siarh_2_geonode_defensivos) (`https://archive.org/details/geodatosbolivia_mmaya_siarh_2_geonode_defensivos`).
[^metadata]: Metadatos de geonode:defensivos en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/mmaya_siarh_2/geonode_defensivos/datapackage.json`).
