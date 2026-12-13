---
type: "Dataset"
title: "Sitios de disposición final de residuos sólidos a nivel nacional"
description: "La capa contiene la ubicación geográfica de los sitios de disposición final de residuos sólidos a nivel nacional, incluyendo rellenos sanitarios, botaderos controlados y botaderos a cielo abierto. Asimismo, incorpora información asociada a la gestión municipal de residuos sólidos, como la generació…"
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
    resource: "https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb"
    title: "Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb)"
  - id: "metadata"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/metadata.json"
    title: "Metadatos de infospie:layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53 en geodatos"
  - id: "datapackage"
    resource: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/datapackage.json"
    title: "Descriptor Frictionless Data Package del dataset"
generated:
  by: "geodatos-odkn/0.1.0"
  at: "2026-08-06T00:00:00Z"
x-odkn:
  class: "data"
  labels:
    pref_label:
      es: "Sitios de disposición final de residuos sólidos a nivel nacional"
    alt_label:
      - "infospie:layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53"
      - "geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb"
  distributions:
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb/dataset.geoparquet"
      media_type: "application/vnd.apache.parquet"
      format: "geoparquet"
      byte_size: 20755
      sha256: "55299292a9ac438f3173ff751d0997ee928325e03b4a01790a5dd2a70da4f679"
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb/dataset.geojson"
      media_type: "application/geo+json"
      format: "geojson"
      byte_size: 88527
    - ref: "https://archive.org/download/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb/dataset.pmtiles"
      media_type: "application/vnd.pmtiles"
      format: "pmtiles"
      byte_size: 38801
      sha256: "c794d862cb70d15e1eab3d35e79266d722a53f59a8908b70f5fe37f4069bd977"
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
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/collection.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
    - standard: "datapackage/2.0"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/datapackage.json"
      format: "application/json"
      publisher:
        name: "Sistema GeoInfo del Ministerio de Planificación"
  contracts:
    - standard: "tableschema/datapackage"
      ref: "https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/datapackage.json"
      format: "application/json"
  coverage:
    spatial_bbox: [-69.556418, -22.711514, -57.754487, -10.791085]
---

# Sitios de disposición final de residuos sólidos a nivel nacional

La capa contiene la ubicación geográfica de los sitios de disposición final de residuos sólidos a nivel nacional, incluyendo rellenos sanitarios, botaderos controlados y botaderos a cielo abierto. Asimismo, incorpora información asociada a la gestión municipal de residuos sólidos, como la generación de residuos, cobertura del servicio de recolección, mecanismos de cobro y prácticas de aprovechamiento (reciclaje y compostaje).

## Ficha técnica

- **Capa original:** `infospie:layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53`[^metadata]
- **Fuente:** [Sistema GeoInfo del Ministerio de Planificación](../services/planificacion_geoinfo.md)
- **Ítem Archive.org:** [`geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb`](https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb)[^archive]
- **Fecha de archivado:** `2026-08-06`
- **EPSG declarado:** `EPSG:4326`
- **Número de entidades:** 168
- **Extensión WGS84:** `[-69.556418, -22.711514, -57.754487, -10.791085]`
- **Esquema tabular (Data Package):** `https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/datapackage.json`[^datapackage]

[^archive]: Ítem archivado en Archive.org (geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb) (`https://archive.org/details/geodatosbolivia_planificacion_geoinfo_infospie_layer_sitios_de_disposicion_final_de_res_2c28aafc79fb`).
[^metadata]: Metadatos de infospie:layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53 en geodatos (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/metadata.json`).
[^datapackage]: Descriptor Frictionless Data Package del dataset (`https://raw.githubusercontent.com/andres-chirinos/geodatos/master/archivar/publicados/planificacion_geoinfo/infospie_layer_sitios_de_disposicion_final_de_residuos_solidos_a_yam53/datapackage.json`).
