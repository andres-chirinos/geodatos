---
type: "Dataset"
title: "Recurrencia Municipal de Inundaciones 2002-2023"
description: "La presente información muestra la recurrencia de inundaciones en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil."
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geoinfo"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/metadata.json"
    title: "Metadatos de infospie:layer_recurrencia_municipal_de_inundaciones_20022023_hbezr en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Recurrencia Municipal de Inundaciones 2002-2023"
    alt_label:
      - "infospie:layer_recurrencia_municipal_de_inundaciones_20022023_hbezr"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 6513261
      sha256: "935435ade39638748e217ce2fb441b5905c0c6bf949e95819f543103dc9c5a19"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 20975478
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 1162599
      sha256: "ed1d69c4bfb84a1b38fcfbe78bbc24edbddbbbe8432fc8969843365505ecaa55"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geoinfo.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.644931, -22.898048, -57.714201, -9.669633]
---

# Recurrencia Municipal de Inundaciones 2002-2023

La presente información muestra la recurrencia de inundaciones en todo el Estado, la misma fue compilada con información recabada por el Observatorio Nacional de Desastres dependiente del Viceministerio de Defensa Civil.

## Ficha técnica

- **Capa original:** `infospie:layer_recurrencia_municipal_de_inundaciones_20022023_hbezr`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 321
- **Extensión WGS84:** `[-69.644931, -22.898048, -57.714201, -9.669633]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_recurrencia_municipal_de_inundacio_7252220bb3d9`).
[^metadata]: Metadatos de infospie:layer_recurrencia_municipal_de_inundaciones_20022023_hbezr en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_recurrencia_municipal_de_inundaciones_20022023_hbezr/datapackage.json`).
