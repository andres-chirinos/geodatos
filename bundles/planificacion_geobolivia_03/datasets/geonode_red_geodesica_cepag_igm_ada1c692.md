---
type: "Dataset"
title: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
description: "La Red de Operaciones Continuas, componente del Marco de Referencia Geocéntrico Nacional (MARGEN), es parte de la Red SIRGAS (Sistema de Referencia Geocéntrico para las Américas), que a su vez está enlazado al Marco Internacional de Referencia Terrestre (ITRF: International Terrestrial Reference Fr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "planificacion_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/metadata.json"
    title: "Metadatos de geonode:red_geodesica_cepag_igm_ada1c692 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-04T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
    alt_label:
      - "geonode:red_geodesica_cepag_igm_ada1c692"
      - "geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5829
      sha256: "8b330614af2f3b5941a8db27fe1d3cdb154ab310182d21af2b903f20231f1de8"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12656
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21262
      sha256: "7f3656e631db6e6b3bab37fe8d1e01ea3fd6b2eff0138df591097b493454df0f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/planificacion_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.94, -22.017, -57.799, -10.999]
---

# Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)

La Red de Operaciones Continuas, componente del Marco de Referencia Geocéntrico Nacional (MARGEN), es parte de la Red SIRGAS (Sistema de Referencia Geocéntrico para las Américas), que a su vez está enlazado al Marco Internacional de Referencia Terrestre (ITRF: International Terrestrial Reference Frame). Además del sistema de referencia geométrico, se ocupa de la definición y representación física de un sistema vertical de referencia basado en alturas elipsoidales y en números geopotenciales. Este mapa contiene las estaciones continuas distribuidos en toda Bolivia, el presente conjunto de datos fue preparado, publicado y digitalizado el 2014 por la sección Centro de Procesamiento y Analisis GNSS (CEPAG) del IGM.

## Ficha técnica

- **Capa original:** `geonode:red_geodesica_cepag_igm_ada1c692`[^metadata]
- **Fuente:** [GeoBolivia en Planificación](../services/planificacion_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692`](https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692)[^archive]
- **Fecha de archivado:** `2026-08-04`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.94, -22.017, -57.799, -10.999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692) (`https://archive.org/details/geodatosbolivia_planificacion_geobolivia_geonode_red_geodesica_cepag_igm_ada1c692`).
[^metadata]: Metadatos de geonode:red_geodesica_cepag_igm_ada1c692 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geobolivia/geonode_red_geodesica_cepag_igm_ada1c692/datapackage.json`).
