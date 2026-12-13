---
type: "Dataset"
title: "Red Férrea del Municipio de Montero - PTDI"
description: "El mapa presenta la ubicación y clasificación de la red ferroviaria en el municipio de Montero, según el PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/metadata.json"
    title: "Metadatos de infospie:layer_red_ferrea_del_municipio_de_montero__ptdi_mh233 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-04-14T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red Férrea del Municipio de Montero - PTDI"
    alt_label:
      - "infospie:layer_red_ferrea_del_municipio_de_montero__ptdi_mh233"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5673
      sha256: "79ba3135e370b2fb7ff2e4d85255a1e40404d4585e62e074fd277236b3291817"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 6622
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 22029
      sha256: "ffbd283385b86e4ac29bf4f62cb6ac618038234c4d237b91a02d8143611534f4"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.261917, -17.395091, -63.201503, -17.299285]
---

# Red Férrea del Municipio de Montero - PTDI

El mapa presenta la ubicación y clasificación de la red ferroviaria en el municipio de Montero, según el PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_red_ferrea_del_municipio_de_montero__ptdi_mh233`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233)[^archive]
- **Fecha de archivado:** `2026-04-14`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 9
- **Extensión WGS84:** `[-63.261917, -17.395091, -63.201503, -17.299285]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233`).
[^metadata]: Metadatos de infospie:layer_red_ferrea_del_municipio_de_montero__ptdi_mh233 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_red_ferrea_del_municipio_de_montero_ptdi_mh233/datapackage.json`).
