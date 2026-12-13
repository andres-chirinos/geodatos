---
type: "Dataset"
title: "Cultivos caña de azúcar en el norte integrado de Santa Cruz"
description: "El mapa muestra las estimaciones de superficie de cultivos priorizados de caña de azúcar en el norte integrado de Santa Cruz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP."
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/metadata.json"
    title: "Metadatos de infospie:layer_cultivos_cana_de_azucar_en_el_norte_integrado_de__psav1 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Cultivos caña de azúcar en el norte integrado de Santa Cruz"
    alt_label:
      - "infospie:layer_cultivos_cana_de_azucar_en_el_norte_integrado_de__psav1"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 1058707
      sha256: "f041a2442690386e1ded88f8fb8421ab91b6a7b1b5a511886fc585d04cf541b9"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 2310156
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 327597
      sha256: "0db4ebf592bc75c3c5e65a0ccc78fa5e2594304fd5baa949d899fc42a42c2fe9"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-63.698246, -18.08798, -62.768389, -16.51686]
---

# Cultivos caña de azúcar en el norte integrado de Santa Cruz

El mapa muestra las estimaciones de superficie de cultivos priorizados de caña de azúcar en el norte integrado de Santa Cruz a través de un análisis multicriterio, elaborado por el Observatorio Agroambiental y Productivo - OAP.

## Ficha técnica

- **Capa original:** `infospie:layer_cultivos_cana_de_azucar_en_el_norte_integrado_de__psav1`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 14
- **Extensión WGS84:** `[-63.698246, -18.08798, -62.768389, -16.51686]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_cultivos_cana_de_azucar_en_el_nort_92c9b9961bb9`).
[^metadata]: Metadatos de infospie:layer_cultivos_cana_de_azucar_en_el_norte_integrado_de__psav1 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_cultivos_cana_de_azucar_en_el_norte_integrado_de_psav1/datapackage.json`).
