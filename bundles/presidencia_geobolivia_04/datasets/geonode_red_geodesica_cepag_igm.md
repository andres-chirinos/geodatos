---
type: "Dataset"
title: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
description: "La Red de Operaciones Continuas, componente del Marco de Referencia Geocéntrico Nacional (MARGEN), es parte de la Red SIRGAS (Sistema de Referencia Geocéntrico para las Américas), que a su vez está enlazado al Marco Internacional de Referencia Terrestre (ITRF: International Terrestrial Reference Fr…"
tags:
  - "dataset"
  - "geodatos"
  - "bolivia"
  - "presidencia_geobolivia"
  - "geoparquet"
  - "pmtiles"
  - "TLP:CLEAR"
sources:
  - id: "archive"
    resource: "https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm"
    title: "Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/metadata.json"
    title: "Metadatos de geonode:red_geodesica_cepag_igm en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-29T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)"
    alt_label:
      - "geonode:red_geodesica_cepag_igm"
      - "geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 5740
      sha256: "e1e611db2909924af05c48768bfb430ac40d4be2fcb421b900de6fe78d73a353"
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 12217
    - ref: "https://archive.org/download/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 21262
      sha256: "7f3656e631db6e6b3bab37fe8d1e01ea3fd6b2eff0138df591097b493454df0f"
  lineage:
    - relation: "prov:wasDerivedFrom"
      path: "/services/presidencia_geobolivia.md"
  relations:
    - predicate: "dct:spatial"
      ref: "wikidata:Q750"
    - predicate: "dcat:theme"
      ref: "geodatos:catalogo/concepts/datos-geograficos-bolivia"
  metadata:
    - standard: "stac/1.1.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/collection.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/datapackage.json"
      format: "application/json"
      publisher:
        name: "GeoBolivia en Presidencia"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-68.94, -22.017, -57.799, -10.999]
---

# Red GPS de Estaciones Continuas (ROC) Sirgas - Bolivia IGM-CEPAG (GNSS)

La Red de Operaciones Continuas, componente del Marco de Referencia Geocéntrico Nacional (MARGEN), es parte de la Red SIRGAS (Sistema de Referencia Geocéntrico para las Américas), que a su vez está enlazado al Marco Internacional de Referencia Terrestre (ITRF: International Terrestrial Reference Frame). Además del sistema de referencia geométrico, se ocupa de la definición y representación física de un sistema vertical de referencia basado en alturas elipsoidales y en números geopotenciales. Este mapa contiene las estaciones continuas distribuidos en toda Bolivia, el presente conjunto de datos fue preparado, publicado y digitalizado el 2014 por la sección Centro de Procesamiento y Analisis GNSS (CEPAG) del IGM.

## Ficha técnica

- **Capa original:** `geonode:red_geodesica_cepag_igm`[^metadata]
- **Fuente:** [GeoBolivia en Presidencia](../services/presidencia_geobolivia.md)
- **Ítem Archive.org:** [`geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm`](https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm)[^archive]
- **Fecha de archivado:** `2026-08-29`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 32
- **Extensión WGS84:** `[-68.94, -22.017, -57.799, -10.999]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm) (`https://archive.org/details/geodatosbolivia_presidencia_geobolivia_geonode_red_geodesica_cepag_igm`).
[^metadata]: Metadatos de geonode:red_geodesica_cepag_igm en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/presidencia_geobolivia/geonode_red_geodesica_cepag_igm/datapackage.json`).
