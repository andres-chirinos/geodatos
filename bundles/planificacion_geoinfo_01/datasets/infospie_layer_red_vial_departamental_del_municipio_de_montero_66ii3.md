---
type: "Dataset"
title: "Red Vial Departamental del Municipio de Montero - PTDI"
description: "El mapa presenta la distribución geográfica de la red vial a nivel departamental en el municipio de Montero, y su clasificación por tipos de camino, conectando centros poblados entre sí, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/metadata.json"
    title: "Metadatos de infospie:layer_red_vial_departamental_del_municipio_de_montero___66ii3 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Vial Departamental del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_red_vial_departamental_del_municipio_de_montero___66ii3"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 7753
      sha256: "dfec18913d97312139ebce236d6af369b336585c8821ada3b27f549f9aa4f328"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 11584
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 24081
      sha256: "d7364879a653fbc2088959d0fcf8d28e4adfddb70b0c98edf01cb428d4dc3f92"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.320294, -17.389898, -63.163728, -17.254687]
---

# Red Vial Departamental del Municipio de Montero - PTDI

El mapa presenta la distribución geográfica de la red vial a nivel departamental en el municipio de  Montero, y su clasificación por tipos de camino, conectando centros poblados entre sí, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_red_vial_departamental_del_municipio_de_montero___66ii3`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 6
- **Extensión WGS84:** `[-63.320294, -17.389898, -63.163728, -17.254687]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_vial_departamental_del_municip_5c42ad6bf63b`).
[^metadata]: Metadatos de infospie:layer_red_vial_departamental_del_municipio_de_montero___66ii3 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_vial_departamental_del_municipio_de_montero_66ii3/datapackage.json`).
