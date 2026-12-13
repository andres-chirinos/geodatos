---
type: "Dataset"
title: "Deforestación en el Municipio de Camiri - PTDI"
description: "El mapa presenta la superficie en hectáreas (ha) de deforestación en el municipio de Camiri, realiza el seguimiento y monitoreo de la pérdida de bosque, en base al PTDI 2021 - 2025."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/metadata.json"
    title: "Metadatos de infospie:layer_deforestacion_en_el_municipio_de_camiri__ptdi_fgyl9 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Deforestación en el Municipio de Camiri - PTDI"
    alt_label:
      - "infospie:layer_deforestacion_en_el_municipio_de_camiri__ptdi_fgyl9"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 34842
      sha256: "1c9a0913eacbe3849bfac8cdf894785c4020e53d0840fc865c8a42613ce83553"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 87857
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 43272
      sha256: "558acaf192c129110ab6daabef53a102d6d83adf3ecb37cd4ef03ff1e9902380"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.672242, -20.207097, -63.386399, -19.873913]
---

# Deforestación en el Municipio de Camiri - PTDI

El mapa presenta la superficie en hectáreas (ha) de deforestación en el municipio de Camiri, realiza el seguimiento y monitoreo de la pérdida de bosque, en base al PTDI 2021 - 2025.

## Ficha técnica

- **Capa original:** `infospie:layer_deforestacion_en_el_municipio_de_camiri__ptdi_fgyl9`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 16
- **Extensión WGS84:** `[-63.672242, -20.207097, -63.386399, -19.873913]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_deforestacion_en_el_municipio_de_c_36e416d23924`).
[^metadata]: Metadatos de infospie:layer_deforestacion_en_el_municipio_de_camiri__ptdi_fgyl9 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_deforestacion_en_el_municipio_de_camiri_ptdi_fgyl9/datapackage.json`).
